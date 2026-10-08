"""The check tool: every patch measured against the README's limits.

    python tools/check.py                 every patch under patches/
    python tools/check.py <patch>...      only these
    python tools/check.py --register <category> "<where it came from>" <patch>...
                                          records the patches' embedded tables
                                          and samples in
                                          tools/provenance/<category>.json

For each patch it renders the folder's phrase at velocity 0.8 and reads the
short-term loudness and true peak; counts the macros; sweeps each macro over
its travel for where it clips and where it stops making a heard difference;
and lists every embedded table and sample with where it came from. A patch
fails where its loudness is outside -16 +/- 2 LUFS short-term, its true peak
is at or over -3 dBTP at any point of a macro, it has more than four macros,
or it embeds audio that no file in tools/provenance/ accounts for.
A patch quieter than the window whose true peak is within 1.5 dB of the limit
passes, as it cannot be louder without clipping; the check says so.
A patch listed in tools/held.json, another author's from before plan.md, is
reported as held: its problems are said and are its author's to settle.

The calmsynth command line is found at ../CalmSynth/target/release/, or by
CALMSYNTH. Exits 1 where any patch fails.
"""

import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CALMSYNTH = os.environ.get("CALMSYNTH") or os.path.join(
    ROOT, "..", "CalmSynth", "target", "release", "calmsynth.exe")
PROVENANCE = os.path.join(ROOT, "tools", "provenance")
PHRASES = os.path.join(ROOT, "tools", "phrases")
HELD = os.path.join(ROOT, "tools", "held.json")

LOUDNESS = -16.0
LOUDNESS_GIVE = 2.0
TRUE_PEAK = -3.0
PEAK_ROOM = 1.5
MOST_MACROS = 4

# Each folder's phrase: at least 3 seconds, so the short-term meter fills.
FOLDER_PHRASES = {
    "bass": "C2:0.5 C2:0.25 D#2:0.25 C2:0.5 G1:0.5 A#1:0.5 C2:1",
    "drum": "C3:0.5 C3:0.5 C3:0.25 C3:0.25 C3:0.5 C3:0.5 C3:1",
    "fx": "C4:4",
    "key": "C4+E4+G4:1 A3+C4+E4:1 F3+A3+C4:1 G3+B3+D4:1",
    "lead": "C4:0.5 D4:0.5 D#4:0.5 G4:0.5 D#4:0.5 D4:0.5 C4:1",
    "pad": "C3+G3+C4+D#4:4",
    "pluck": "C4:0.25 D#4:0.25 G4:0.25 C5:0.25 G4:0.25 D#4:0.25 C4:0.5 _:0.5 C4:0.25 D#4:0.25 G4:0.25 C5:0.75",
    "physical": "C4:1 E4:1 G4:1 C5:1",
}
DEFAULT_PHRASE = FOLDER_PHRASES["lead"]


def run(*args):
    done = subprocess.run([CALMSYNTH, *args], capture_output=True, text=True,
                          encoding="utf-8", cwd=ROOT)
    if done.returncode != 0:
        raise RuntimeError(f"calmsynth {' '.join(args)}: {done.stderr.strip()}")
    return done.stdout


def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def phrase_for(rel):
    """The folder's phrase, unless a file in tools/phrases/ gives the patch
    its own: {"patches/<folder>/<file>": "<notes>"}."""
    overrides = {}
    if os.path.isdir(PHRASES):
        for name in sorted(os.listdir(PHRASES)):
            if name.endswith(".json"):
                overrides.update(load_json(os.path.join(PHRASES, name), {}))
    key = rel.replace("\\", "/")
    if key in overrides:
        return overrides[key]
    folder = key.split("/")[1] if key.count("/") >= 2 else ""
    return FOLDER_PHRASES.get(folder, DEFAULT_PHRASE)


def embedded(patch):
    """Every embedded table and sample, as (kind, name, hash)."""
    found = []
    names = {}
    for module in patch.get("modules", []):
        for value in module.get("settings", {}).values():
            if isinstance(value, dict) and "table" in value:
                names.setdefault(("table", value["table"]), value.get("name", ""))
            if isinstance(value, dict) and "sample" in value:
                names.setdefault(("sample", value["sample"]), value.get("name", ""))
    for i, table in enumerate(patch.get("tables", [])):
        digest = hashlib.sha256(table["data"].encode()).hexdigest()[:16]
        found.append(("table", names.get(("table", i), f"table {i + 1}"), digest))
    for i, sample in enumerate(patch.get("samples", [])):
        audio = sample.get("audio")
        if audio is None:
            found.append(("sample", sample.get("name", ""), None))
            continue
        digest = hashlib.sha256(audio["data"].encode()).hexdigest()[:16]
        found.append(("sample", sample.get("name", f"sample {i + 1}"), digest))
    return found


def macros(show):
    """The macros by number, with their names and whether they run -1 to 1."""
    found = {}
    for m in re.finditer(r'^module "([^"]+)": macro,', show, re.M):
        name = m.group(1)
        number = re.search(rf'^"{re.escape(name)}" setting macro: (\d+)', show, re.M)
        bipolar = re.search(rf'^"{re.escape(name)}" setting range: -1 to 1', show, re.M)
        if number:
            found[int(number.group(1))] = (name, bool(bipolar))
    return dict(sorted(found.items()))


def unheard(out, values):
    """The stretches of a sweep where no measure is heard to change."""
    gaps = set(range(len(values) - 1))
    for measure in ("loudness", "peak", "brightness"):
        line = re.search(rf"^{measure}: (.*)$", out, re.M)
        if not line:
            continue
        if "no heard change over the sweep" in line.group(1):
            continue
        dead = set()
        for a, b in re.findall(r"no heard change from macro \d+ (\S+?) to macro \d+ (\S+?)(?:;|$)", line.group(1)):
            if a in values and b in values:
                dead |= set(range(values.index(a), values.index(b)))
        gaps &= dead
    stretches, start = [], None
    for i in range(len(values)):
        if i in gaps and start is None:
            start = i
        if i not in gaps and start is not None:
            stretches.append(f"{values[start]}..{values[i]}")
            start = None
    return stretches


def check(path):
    rel = os.path.relpath(path, ROOT).replace("\\", "/")
    problems, notes = [], []
    with open(path, encoding="utf-8") as f:
        patch = json.load(f)
    phrase = phrase_for(rel)

    a = json.loads(run("--patch", path, "analyze", "--notes", phrase, "--velocity", "0.8", "--json"))
    short = a["loudness"]["short_term_max"]
    if short is None:  # a render shorter than the short-term meter's 3 s
        short = a["loudness"]["integrated"]
        notes.append("the render is under 3 s, so its integrated loudness stands for short-term")
    peak = a["loudness"]["true_peak"]
    notes.append(f"short-term {short:.1f} LUFS, true peak {peak:.1f} dBTP, integrated {a['loudness']['integrated']:.1f} LUFS")
    if short < LOUDNESS - LOUDNESS_GIVE and peak >= TRUE_PEAK - PEAK_ROOM:
        notes.append(f"quieter than the window, held down by its true peak: a crest of {peak - short:.1f} dB")
    elif abs(short - LOUDNESS) > LOUDNESS_GIVE:
        problems.append(f"short-term loudness {short:.1f} LUFS, outside {LOUDNESS - LOUDNESS_GIVE:.0f} to {LOUDNESS + LOUDNESS_GIVE:.0f}")
    if peak >= TRUE_PEAK:
        problems.append(f"true peak {peak:.1f} dBTP, at or over {TRUE_PEAK:.0f}")

    found = macros(run("--patch", path, "show"))
    if len(found) > MOST_MACROS:
        problems.append(f"{len(found)} macros, more than {MOST_MACROS}")
    for number, (name, bipolar) in found.items():
        travel = "-1..1" if bipolar else "0..1"
        out = run("--patch", path, "sweep", "macro", str(number), travel, "--notes", phrase,
                  "--measure", "loudness,peak,brightness")
        steps = re.findall(r"^at macro \d+ (\S+): loudness (\S+) LUFS, peak (\S+) dBTP", out, re.M)
        loud = [float(s[1]) for s in steps]
        peaks = [(float(s[2]), s[0]) for s in steps]
        worst = max(peaks)
        line = f"macro {number} \"{name}\" {travel}: loudness {min(loud):.1f} to {max(loud):.1f} LUFS, highest peak {worst[0]:.1f} dBTP at {worst[1]}"
        quiet = unheard(out, [s[0] for s in steps])
        if quiet:
            line += f"; no heard change in loudness, peak, or brightness over {', '.join(quiet)}"
        notes.append(line)
        if worst[0] >= TRUE_PEAK:
            problems.append(f"macro {number} \"{name}\" peaks at {worst[0]:.1f} dBTP at {worst[1]}")

    provenance = known()
    for kind, name, digest in embedded(patch):
        if digest is None:
            notes.append(f"{kind} \"{name}\": not embedded, found by its path")
            problems.append(f"{kind} \"{name}\" is not embedded, so the patch does not stand alone")
        elif digest in provenance:
            notes.append(f"{kind} \"{name}\": {provenance[digest]}")
        else:
            problems.append(f"{kind} \"{name}\" ({digest}) is not accounted for in tools/provenance/")
    return rel, phrase, problems, notes


def known():
    """Every recorded source, from all of tools/provenance/."""
    found = {}
    if os.path.isdir(PROVENANCE):
        for name in sorted(os.listdir(PROVENANCE)):
            if name.endswith(".json"):
                found.update(load_json(os.path.join(PROVENANCE, name), {}))
    return found


def register(category, source, paths):
    into = os.path.join(PROVENANCE, f"{category}.json")
    provenance = load_json(into, {})
    already = known()
    for path in paths:
        with open(path, encoding="utf-8") as f:
            patch = json.load(f)
        for kind, name, digest in embedded(patch):
            if digest and digest not in already and digest not in provenance:
                provenance[digest] = source
                print(f"registered {kind} \"{name}\" of {os.path.relpath(path, ROOT)}: {source}")
    os.makedirs(PROVENANCE, exist_ok=True)
    with open(into, "w", encoding="utf-8", newline="\n") as f:
        json.dump(provenance, f, indent=2, sort_keys=True)
        f.write("\n")


def main(argv):
    if argv and argv[0] == "--register":
        register(argv[1], argv[2], argv[3:])
        return 0
    paths = argv or sorted(
        os.path.join(d, f) for d, _, fs in os.walk(os.path.join(ROOT, "patches"))
        for f in fs if f.endswith(".calmsynth"))
    failed = 0
    held = load_json(HELD, {})
    for path in paths:
        try:
            rel, phrase, problems, notes = check(path)
        except Exception as e:  # a patch that will not render fails
            rel, phrase, problems, notes = os.path.relpath(path, ROOT), "", [str(e)], []
        if problems and rel in held:
            print(f"held: {rel} ({held[rel]})")
        else:
            print(f"{'FAIL' if problems else 'pass'}: {rel}")
            failed += bool(problems)
        for p in problems:
            print(f"  fails: {p}")
        for n in notes:
            print(f"  {n}")
    print(f"{len(paths) - failed} of {len(paths)} pass")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
