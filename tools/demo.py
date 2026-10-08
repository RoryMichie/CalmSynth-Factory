"""Demos for the listening pass, in demos/ (gitignored).

    python tools/demo.py <patch>...      the patch's phrase, as the check plays
                                         it, to demos/<folder>/<patch>.ogg
    python tools/demo.py --macros <patch>...
                                         and each macro at 0.5 and 1 beside it

A patch's demo is at the patch's own level, as the check measured it, so a
jump between demos is a jump between patches. The tutorial runner's --demo
writes a demo after each block instead, brought to one loudness, so what each
step adds is heard and not how much louder it is. Needs ffmpeg.
"""

import json
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check import DEFAULT_PHRASE, FOLDER_PHRASES, ROOT, macros, phrase_for, run  # noqa: E402

DEMOS = os.path.join(ROOT, "demos")
MATCHED = -16.0


def ogg(wav, to, gain_db=0.0):
    os.makedirs(os.path.dirname(to), exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", f"volume={gain_db:.2f}dB",
                    "-c:a", "libvorbis", "-q:a", "6", to], check=True)


def render(patch, phrase, to, matched=False, macro=None):
    """Renders the phrase to an .ogg; matched brings it to -16 LUFS integrated."""
    with tempfile.TemporaryDirectory() as work:
        wav = os.path.join(work, "demo.wav")
        extra = ["--macro", macro] if macro else []
        run("--patch", patch, "render", "-o", wav, "--notes", phrase, "--velocity", "0.8", *extra)
        gain = 0.0
        if matched:
            a = json.loads(run("analyze", wav, "--json"))
            loud = a["loudness"]["integrated"]
            if loud is not None and loud > -70:
                gain = MATCHED - loud
        ogg(wav, to, gain)


def demo(path, with_macros):
    rel = os.path.relpath(path, ROOT).replace("\\", "/")
    folder = rel.split("/")[1]
    stem = os.path.splitext(os.path.basename(path))[0]
    phrase = phrase_for(rel)
    out = os.path.join(DEMOS, folder, f"{stem}.ogg")
    render(path, phrase, out)
    made = [out]
    if with_macros:
        for number, (name, bipolar) in macros(run("--patch", path, "show")).items():
            for value in (["-1", "1"] if bipolar else ["0.5", "1"]):
                to = os.path.join(DEMOS, folder, f"{stem} - {name} {value}.ogg")
                render(path, phrase, to, macro=f"{number}={value}")
                made.append(to)
    return made


def main(argv):
    with_macros = False
    if argv and argv[0] == "--macros":
        with_macros, argv = True, argv[1:]
    for path in argv:
        for made in demo(path, with_macros):
            print(os.path.relpath(made, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
