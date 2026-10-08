# The library

What the factory library is to become, the rules a session building it works under, and how an unattended session runs. The README says what a factory patch is; this file says how the library grows.

## 1. Aim

A library of tutorials and patches large enough to stand beside Surge XT's, where its sounds are rarely filler. Accessible synthesis resources barely exist: the modern ones are videos, visual, with little commentary and steps left out. A tutorial here leaves nothing out, because its steps are the commands that make its patch, and a test says so.

There is no ceiling on numbers. A session aims high and the listening pass keeps what is good.

## 2. Layout

* tutorials/<category>/<name>.md, the categories those of patches/.
* patches/<category>/, as the README has them. A tutorial's patch and its family live here with everyone else's.
* wavetables/, formula tables and tables cut from our own renders.
* demos/, local renders for the listening pass; gitignored.
* tools/, the check tool (check.py), the tutorial runner (tutorial.py), and demos (demo.py), each saying how it is used at its head. The runner also measures each variation against the patch it was loaded from and warns where the two are under 4 dB apart, as a variation that only moves a quiet part of the sound is heard as its parent. tools/provenance/ records where each embedded table and sample came from, a file per category so agents working at once never write one file; tools/phrases/ gives a patch a phrase of its own where its folder's does not suit it; tools/held.json lists other authors' patches whose problems are theirs to settle.
* review.md, what is built and not yet heard: one line a patch, what to listen for, what was measured.

## 3. What a tutorial is

* Written in the manual's terms, which a reader knows by the time they come here: modules and their parts by name, with no keyboard shortcuts and no expected speech.
* One or two ideas, each of which works musically on its own: a falling filter envelope, a pitch envelope on a sine, a ratio that makes a tine.
* Every edit is a fenced `calmsynth` block. The runner in tools/ replays the blocks in order from `calmsynth new` and diffs the result against the shipped patch, so a tutorial that drifts from its patch fails.
* It ends with a family: three to five variations by a macro or one changed setting, each its own patch. That is the honest way to breadth.
* The source may be named freely in the prose ("the 808's bridged-T kick"); the patch's name is its sound.

## 4. Names

The familiar preset style, a few words, the least ambiguous: "808 Kick", "Moog Bass", "DX Marimba". The folder gives the category.

## 5. Rules for an unattended session

* Tools first. The check tool renders every patch at velocity 0.8, reports loudness and true peak against the README's limits, sweeps each macro for where it stops mattering and where it clips, counts the macros, and lists any embedded audio. The runner replays tutorials. Both run before every commit.
* Embedded audio is a render of a patch in this library or a table made by formula, and the check tool says which. Nothing else is embedded.
* A patch that fails the check is not committed.
* Every patch goes into review.md with a demo in demos/ and a line saying what to listen for and what was measured. Nothing is described as heard until the player has heard it; "measured" and "heard" are different words here.
* The CalmSynth docs under docs/modules and docs/engine are the truth for what a module does; the public manual is behind them. Surge XT's source is open to read and port from, under the same licence.
* Each agent writes only files it makes, and checks a path is free before writing one: a write over another's file is silent, and in the first run it happened four times. The shared files are split by category (tools/provenance/<slug>.json, tools/phrases/<slug>.json, review.d/<slug>.md), so there is nothing to merge but review.d into review.md. Agents run no git and do not build CalmSynth, whose command line they all share; the lead commits each category as it finishes.

## 6. Categories

The first ideas in each; a session adds its own.

* **Synthesis essentials.** Moog-style bass with a falling filter envelope; DX bass, marimba, guitar, and piano in the classic FM kit; M1 organ bass; a pitch envelope on a sine for a clicky pluck; the one-gimmick sounds that just work.
* **Classic analog.** Minimoog bass and lead, SH-101 acid, Juno chorus pad and brass, Prophet strings.
* **Drum machines.** The 808 and 909, synthesised from their circuits: the 808 kick a bridged-T resonator pinged by a pulse, the 909 kick an oscillator with a pitch envelope and a click, the cowbell two squares at 540 and 800 Hz through a bandpass, the hats six squares at 205.3, 304.4, 369.6, 522.7, 540, and 800 Hz through a bandpass and a highpass, snares as resonances plus filtered noise. Built from the schematics; measured with `compare` against the drum machine collection on the workstation (C:\music hq\mega drum machines collection) when it is to hand.
* **Drums and percussion beyond the machines.** Acoustic kits by resonators and the kits; congas, claves, shakers.
* **Colour bass and growls.** The upper reach of the wavetable oscillator: the wavetable editor, resampling a render into a table, the spectral compressor in sidechain match with mix at -1 as a spectral interpolation between two sounds, formant and vocoder movement.
* **EDM staples.** The Zedd-style bass, the distorted future house lead, supersaws, plucks.
* **Modern keys.** Chillout and R&B keys, the spectral gate as docs/modules/effects/spectral-compressor.md section 3.2 has it, physical models beside synths, downsampling and crushing used lightly. Watery and wavy, not muddy; the gate just under the quiet partials, never high enough to sound like a bad encoder.
* **Physical modelling.** The kits as they come, and the same instruments built from parts beside them.
* **Generative and sequenced.** Logic, counter, probability gate, sample and hold, and Lorenz into pitch and gates: self-playing textures and arpeggios.
* **FX hits.** Risers, downlifters, impacts, whooshes, lasers.
* **Chiptune.** Pulse width, arpeggio by counter, noise drums.
* **Vocal and formant.** Talking basses, choir pads, the vocoder.
* **Pads and textures.** Granular and Nimbus pads, Shepard tones.
* **Wavetables.** Formula tables: analog shapes, PWM morphs, formant series, additive sets, phase distortion, spectral morphs from our own renders.

## 7. How a session runs

1. Pull; build the command line (`cargo build --release -p calmsynth-cli` in the CalmSynth repo); read this file, the README, and the calmsynth skill.
2. Build or check tools/ and run them over what is already here.
3. Fan out one agent per category with this file, the README, the skill, and the category's first ideas; each builds tutorials, their patches, and their families, checks them, renders demos, and writes its lines in review.md.
4. Merge, run the tools over everything, commit, push.
5. The player's listening pass over review.md decides what stays; a line is removed when its patch is heard and kept, and the patch removed when it is not.
