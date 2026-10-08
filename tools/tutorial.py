"""The tutorial runner: replays a tutorial's steps and diffs what they make
against the patches it ships.

    python tools/tutorial.py                  every tutorial under tutorials/
    python tools/tutorial.py <tutorial.md>... only these
    python tools/tutorial.py --write <tutorial.md>...
                                              writes the patches the steps make
    python tools/tutorial.py --no-apart ...   without measuring variations
    python tools/tutorial.py --demo <tutorial.md>...
                                              and renders the working patch
                                              after every block, to
                                              demos/tutorials/<tutorial>/

A tutorial's steps are its fenced `calmsynth` blocks, in order, each line a
command as it follows `calmsynth` on the command line, `#` for a comment. They
run on one working patch, which starts as `calmsynth new` makes it:

* `new` starts the working patch afresh.
* `load "patches/<folder>/<file>"` starts it from a shipped patch, as a
  family's variation starts from its tutorial's patch.
* `save "patches/<folder>/<file>"` is where the working patch must equal the
  shipped file. The patch's name and author are left out of the comparison;
  --write sets them from the file name, its tag after the last space.
* `render`, `analyze`, `show`, and the other commands that change nothing are
  for the reader and are passed over.
* Every other line is an edit, run by `calmsynth batch`.

A patch saved after a `load` is a variation, and is measured against the
patch it was loaded from: both play the folder's phrase (tools/check.py),
and `calmsynth differ` says how far apart they are heard, in dB on average.
Under 4 dB a variation is said to be near its parent, as a variation heard
as its parent measured 0 to 1.7 and one heard as different 3.7. It is a
warning, not a failure, and dB is not everything: a variation that only
transposes measures far from its parent and still sounds like it.
--no-apart passes this over.

Paths are from the repository's root. Exits 1 where any tutorial differs.
"""

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CALMSYNTH = os.environ.get("CALMSYNTH") or os.path.join(
    ROOT, "..", "CalmSynth", "target", "release", "calmsynth.exe")

AUTHORS = {
    "CL": "Claude (Anthropic)",
    "CC": "Rory A. Michie (CalmComputers)",
}
READING = {"render", "analyze", "show", "describe", "sweep", "partials", "movement",
           "compare", "differ", "kinds", "play", "stop", "fit", "instances", "recent",
           "help"}
LEFT_OUT = ("name", "author", "author_tag")
NEAR = 4.0


def run(*args):
    done = subprocess.run([CALMSYNTH, *args], capture_output=True, text=True,
                          encoding="utf-8", cwd=ROOT)
    if done.returncode != 0:
        raise RuntimeError(f"calmsynth {' '.join(args)}:\n{done.stdout.strip()}\n{done.stderr.strip()}")
    return done.stdout


def heard_apart(parent, patch, target, work):
    """How far apart a variation and its parent are heard, in dB on average,
    over the phrase the check plays for the variation."""
    import check
    phrase = check.phrase_for(target)
    a, b = os.path.join(work, "variation.wav"), os.path.join(work, "parent.wav")
    run("--patch", patch, "render", "--out", a, "--notes", phrase)
    run("--patch", parent, "render", "--out", b, "--notes", phrase)
    found = re.search(r"([\d.]+) dB apart on average where either is heard",
                      run("differ", a, "--against", b))
    return float(found.group(1)) if found else None


def blocks(path):
    """The lines of each calmsynth block, with their line numbers, and after
    each block an entry (None, the heading it is under)."""
    found, inside, heading = [], False, ""
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, 1):
            stripped = line.strip()
            if not inside and stripped.startswith("#"):
                heading = stripped.lstrip("#").strip()
            if not inside and stripped.startswith("```") and stripped[3:].strip().split(" ")[0] == "calmsynth":
                inside = True
                continue
            if inside and stripped.startswith("```"):
                inside = False
                found.append((None, heading))
                continue
            if inside and stripped and not stripped.startswith("#"):
                if stripped.startswith("calmsynth "):
                    stripped = stripped[len("calmsynth "):]
                found.append((number, stripped))
    return found


def comparable(path):
    with open(path, encoding="utf-8") as f:
        patch = json.load(f)
    for key in LEFT_OUT:
        patch.pop(key, None)
    return patch


def differences(made, shipped, where=""):
    """The first few places two patches part, as paths into the JSON."""
    if type(made) is not type(shipped):
        return [f"{where or 'patch'}: made {json.dumps(made)[:80]}, shipped {json.dumps(shipped)[:80]}"]
    if isinstance(made, dict):
        out = []
        for key in sorted(set(made) | set(shipped)):
            if key not in made:
                out.append(f"{where}/{key}: only in the shipped patch")
            elif key not in shipped:
                out.append(f"{where}/{key}: only in what the steps made")
            else:
                label = key
                if key == "modules":
                    pass
                out += differences(made[key], shipped[key], f"{where}/{label}")
        return out
    if isinstance(made, list):
        if len(made) != len(shipped):
            names = lambda xs: [x.get("name") for x in xs if isinstance(x, dict) and "name" in x]
            extra = f" ({names(made)} against {names(shipped)})" if names(made) else ""
            return [f"{where}: {len(made)} made, {len(shipped)} shipped{extra}"]
        out = []
        for i, (a, b) in enumerate(zip(made, shipped)):
            label = a.get("name", i) if isinstance(a, dict) else i
            out += differences(a, b, f"{where}/{label}")
        return out
    if made != shipped:
        return [f"{where}: made {json.dumps(made)[:80]}, shipped {json.dumps(shipped)[:80]}"]
    return []


def replay(tutorial, write, demo=False, measure=True):
    rel = os.path.relpath(tutorial, ROOT).replace("\\", "/")
    work = tempfile.mkdtemp(prefix="calmsynth-tutorial-")
    patch = os.path.join(work, "working.calmsynth")
    edits, problems, saved, distances = [], [], [], []
    parent = None

    def flush():
        if not edits:
            return
        batch = os.path.join(work, "steps.txt")
        with open(batch, "w", encoding="utf-8") as f:
            f.write("\n".join(line for _, line in edits) + "\n")
        try:
            run("--patch", patch, "batch", batch)
        except RuntimeError as e:
            raise RuntimeError(f"{rel}, lines {edits[0][0]} to {edits[-1][0]}: {e}")
        edits.clear()

    shown = 0
    try:
        run("new", patch)
        for number, line in blocks(tutorial):
            if number is None:
                if demo:
                    flush()
                    shown += 1
                    import demo as demos
                    folder = rel.split("/")[1] if rel.count("/") >= 2 else ""
                    phrase = demos.FOLDER_PHRASES.get(folder, demos.DEFAULT_PHRASE)
                    stem = os.path.splitext(os.path.basename(tutorial))[0]
                    title = re.sub(r'[<>:"/\\|?*]', "", line)
                    demos.render(patch, phrase, os.path.join(demos.DEMOS, "tutorials", stem, f"{shown:02d} {title}.ogg"), matched=True)
                continue
            words = shlex.split(line)
            command = words[0]
            if command in READING:
                continue
            if command in ("new", "load", "save"):
                flush()
            if command == "new":
                run("new", patch, "--force")
                parent = None
            elif command == "load":
                shutil.copyfile(os.path.join(ROOT, words[1]), patch)
                parent = words[1]
            elif command == "save":
                target = words[1]
                full = os.path.join(ROOT, target)
                if measure and parent:
                    distances.append((target, parent, heard_apart(os.path.join(ROOT, parent), patch, target, work)))
                if write:
                    stem = os.path.splitext(os.path.basename(target))[0]
                    name, _, tag = stem.rpartition(" ")
                    if tag not in AUTHORS:
                        raise RuntimeError(f"{rel}, line {number}: {target} ends with no author's tag")
                    run("--patch", patch, "name", name)
                    run("--patch", patch, "author", AUTHORS[tag], "--tag", tag)
                    os.makedirs(os.path.dirname(full), exist_ok=True)
                    shutil.copyfile(patch, full)
                    saved.append(target)
                elif not os.path.exists(full):
                    problems.append(f"line {number}: {target} is not shipped")
                else:
                    apart = differences(comparable(patch), comparable(full))
                    if apart:
                        problems.append(f"line {number}: {target} differs from what the steps make:")
                        problems += [f"  {d}" for d in apart[:12]]
                    saved.append(target)
            else:
                edits.append((number, line))
        flush()
        if edits == [] and not saved:
            problems.append("no save: the steps are not checked against any patch")
    except RuntimeError as e:
        problems.append(str(e))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return rel, saved, problems, distances


def main(argv):
    write = demo = False
    measure = True
    while argv and argv[0] in ("--write", "--demo", "--no-apart"):
        write |= argv[0] == "--write"
        demo |= argv[0] == "--demo"
        measure &= argv[0] != "--no-apart"
        argv = argv[1:]
    paths = argv or sorted(
        os.path.join(d, f) for d, _, fs in os.walk(os.path.join(ROOT, "tutorials"))
        for f in fs if f.endswith(".md"))
    failed = 0
    for path in paths:
        rel, saved, problems, distances = replay(path, write, demo, measure)
        verb = "wrote" if write else "matches"
        print(f"{'FAIL' if problems else 'pass'}: {rel}" + (f", {verb} {len(saved)} patches" if saved else ""))
        for p in problems:
            print(f"  {p}")
        for target, parent, db in distances:
            name, of = os.path.basename(target), os.path.basename(parent)
            if db is None:
                print(f"  {name}: differ said nothing of how far it is from {of}")
            else:
                near = f"near its parent, under {NEAR:.0f} dB: " if db < NEAR else ""
                print(f"  {near}{name} is {db:.1f} dB from {of}")
        failed += bool(problems)
    print(f"{len(paths) - failed} of {len(paths)} pass")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
