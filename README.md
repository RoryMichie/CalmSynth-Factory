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

- A patch's file name ends with its author's tag after a space, such as `Brutal Drops SM.calmsynth`. CC is CalmComputers; SM is StaticMaster; CL is Claude (Anthropic).
- Patches are .calmsynth files (JSON), so changes to them diff and review as text.
- A patch embeds its wavetables, so a patch built on a factory wavetable carries its own copy and does not depend on this folder.
- Patches from an older format can be brought up to date with `calmsynth migrate <folder>`.
