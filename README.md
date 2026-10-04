# CalmSynth Factory

The curated factory patches and wavetables shipped with CalmSynth.

## 1. Layout

- wavetables: every factory wavetable, as .wav or .wt.
- patches/bass
- patches/drum
- patches/fx
- patches/key
- patches/lead
- patches/pad
- patches/pluck
- patches/physical

## 2. Notes

- Patches are .calmsynth files (JSON), so changes to them diff and review as text.
- A patch that uses a factory wavetable should refer to it in wavetables, not to a copy elsewhere.
- Patches from an older format can be brought up to date with `calmsynth migrate <folder>`.
