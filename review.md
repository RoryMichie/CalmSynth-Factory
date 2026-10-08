# Review

What is built and not yet heard, for the player's listening pass: one line a patch, what to listen for, and what was measured. A line is removed when its patch is heard and kept; the patch is removed when it is not. "Measured" is what the check tool and the command line said; nothing here has been heard until the player has heard it.

Demos are in demos/ (gitignored, made by tools/demo.py and `tools/tutorial.py --demo`): demos/<folder>/<patch>.ogg at the patch's own level, with each macro at its middle and top beside it; demos/tutorials/<tutorial>/ the patch after each step, all at one loudness.

## 1. Bass

* **Moog Bass CL** (tutorials/bass/Moog Bass.md): two saws an octave apart, eight cents apart, into a 24 dB ladder at 140 Hz, Q 1.6, opened 2500 Hz by an envelope falling 60 dB in 0.8 s; mono, retriggering. Listen for: a pluck at every note's front closing to a round body within half a second, the slow beat between the oscillators, and whether the resonance honks or whistles. Measured: -15.9 LUFS short-term, -6.7 dBTP; macros contour, resonance, decay, all under -5 dBTP at 1.
* **Moog Bass Pluck CL**: the amplitude falls to nothing with the filter, in 0.5 s. Listen for: room between notes, no click at the end. Measured: -16.1 LUFS, -4.4 dBTP.
* **Moog Bass Squelch CL**: Q 4, opened 4000 Hz. Listen for: the vowel of the fall, and whether the resonance is too sharp at the bottom of the range. Measured: -17.0 LUFS, -7.0 dBTP.
* **Moog Bass Round CL**: the lower oscillator a square, opened 600 Hz, Q 0.8. Listen for: a bass that sits under a mix. Measured: -15.2 LUFS, -6.1 dBTP.
* **Moog Bass Driven CL**: the ladder driven 12 dB. Listen for: thickness, and whether the drive is heard as drive or only as level. Measured: -15.9 LUFS, -10.8 dBTP; the ladder keeps its level as it is driven, so its dB went up 5 to match.
