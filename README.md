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
- patches/flows: sounds made with the factory flows, each flow's in a folder of its own: kruudster (Kruudster's factory banks, converted), crio (Crio's factory bank, converted) and rmpx (RMPx's factory bank, converted). They keep their plugins' own levels and are not held to section 3.
- flows: factory flows (.calmflow), each a synthesizer or a gesture played as one module behind its own controls, inserted with the Flow button of an insert or replace (CalmSynth's docs/engine/flows.md).

## 2. Notes

- A patch's file name ends with its author's tag after a space, such as `Brutal Drops SM.calmsynth`. CC is CalmComputers; SM is StaticMaster; CL is Claude (Anthropic); XB is Xenobioz, GV Gustavo Valletto, and H and IW the sound designers of Ian Webster's RMPx, whose plugins' presets were converted.
- Patches are .calmsynth files (JSON), so changes to them diff and review as text. A flow file is the same format, holding one flow.
- Minimoog CL is built by a script in the CalmSynth repository, flows/minimoog.py, whose README says how to make it again; a change is made there and the file copied here. Version 3 marks ten numbers for the controller's fitter.
- DX7 CL is the Yamaha DX7, built by a script in the CalmSynth repository, flows/dx7.py, on the classic FM kit under the DX7's laws (ported from Dexed): six operators, the 32 algorithms, its envelopes, levels, keyboard scaling, velocity, pitch envelope, and LFO, its panel's parameters in their own names and 0 to 99. `calmsynth import <file.syx>` puts a DX7 voice or a bank of 32 onto it. A change is made there and the file copied here. Version 3 marks fifteen numbers for the controller's fitter. Both need CalmSynth d779df7 or later, which knows the controls' `fitted` setting.
- The analog classics are each built by a script in the CalmSynth repository on flows/analog.py, which flows/README.md describes, section by section, with what was measured and what is chosen rather than measured; a change is made there and the file copied here. Juno-106 CL is the Roland Juno-106: its DCO with saw, pulse and PWM, sub, and noise, the four-place high pass, the four-pole filter, the envelope, the VCA, and the chorus, I, II, or both. Prophet-5 CL is the Sequential Circuits Prophet-5, its Poly-Mod and wheel-mod; MS-20 CL the Korg MS-20, its two screaming filters in series. TB-303 CL the Roland TB-303, its accent and the patch's glide for its slide. OB-Xa CL the Oberheim OB-Xa, its 12 and 24 dB filters. Jupiter-8 CL the Roland Jupiter-8, its sync and cross mod. CS-80 CL the Yamaha CS-80, its two channels a voice, touch response, and ring modulator. Odyssey CL the ARP Odyssey, its sample and hold, ring modulator, and two filter revisions. SH-101 CL the Roland SH-101, its sub types and envelope triggers. Sounds made with each are in patches/flows, a folder to each.
- Kruudster CL is Xenobioz's Kruudster (SynthEdit, 2014), reverse engineered from its DLL and measured against the running plugin: its oscillators, A-B and AB-C sections, ten filter modes, envelopes, LFOs, randomizer, step modulator, arpeggiator and delays, in its own names and ranges. Built by Claude's generator outside this repository. It is large (about 1,300 modules); a sound made with it plays at a third of the work once what its switches leave silent is taken out.
- Crio CL is Solcito Musica's Crio 2.0 (Gustavo Valletto, FlowStone, 2015), rebuilt from the schematic inside its DLL and measured against the running plugin: three voices with sine, saw, square, pulse, FM and ring modulation, noise, a sub, an envelope with curves, a state-variable or comb filter, an LFO that can step onto a scale, slide, and an amp with limiter, saturation and boost. Monophonic: play it in a mono patch with no glide, as its own slide glides. Built by Claude's generator outside this repository.
- RMPx CL is Ian Webster's RMPx (SynthEdit, 2012), reverse engineered from its DLL and measured against the running plugin: two layers, each with its own key range and arpeggiator (RMPx's phrase arpeggiator: its modes, octaves, clock divisions and 16-step gate pattern), each layer a flow with voices of its own played by CalmSynth's arpeggiator, which plays the keys in its range as they are held when off. Layer 1 is an eight-copy unison oscillator with noise, delayed vibrato, envelope, low and high pass, echo, phaser and ensemble; layer 2 a plucked string phase-modulating an oscillator, with harmonics, envelope, a key-tracked filter and chorus; then reverb. Its 128 factory programs, converted onto it, are in patches/flows/rmpx; they sound a median 2.9 dB apart from the plugin with the arpeggiators off, and the arpeggiators play the plugin's notes. It is heavy: with 16 notes held on one thread, the whole flow takes 93 percent of a block's real time; a converted program, with what its switches leave silent taken out, from about 28 to 94 percent, an arpeggiated one about a third. Built by Claude's generator outside this repository; from version 1 the flow and its programs are changed here and not generated again. Version 1 times each envelope's release from full (CalmSynth's "timed from full" release shape) where version 0 fed the envelope's level back into its release: the same samples to the bit, without the cycle that ran every envelope a sample at a time, the whole flow about 15 percent lighter. Version 2 (tools/rmpx2.py, which says how) builds each layer once, where version 1 built it three times, its voices, a copy an octave up for the arpeggiator's octaves, and a mono path, with the arpeggiator a machine of functions telling each voice when to open: the whole flow from 177 to 93 percent of a block with 16 notes held, an arpeggiated program from about 91 to 33 to 51, the others as they were. Mono/Poly is the layer's polyphony, Mono Legato folded in, its mono retriggering gliding always; Portamento its glide time in seconds; Arp Mode the arpeggiator's mode. Each layer reuses a key's old voice when it is played again, its oscillators restarting only at a first note, as RMPx opens a held key's voice again with its oscillators running on. Over the 128 programs rendered by both versions: those without the arpeggiator alike, and the 20 arpeggiated within 0.5 dB of loudness but three (Magic Stories 1.2, AllOvaThePlace 1.0, PD Silver Chrome 1.0) and 0.81 to 0.99 alike in spectrum, a median 0.91.
- A patch embeds its wavetables, so a patch built on a factory wavetable carries its own copy and does not depend on this folder.
- Patches from an older format can be brought up to date with `calmsynth migrate <folder>`.

## 3. What a factory patch is

A factory patch is one a producer plays as it is or starts from, so it drops into a mix and its important controls are in reach.

- At most four macros, each a named gesture ("bark", "space"); macro 1 is the patch's main gesture. A macro at 0 is the patch as designed, and every point of its travel is usable. Few patches need more, and more become onerous to examine.
- Loudness: a short phrase at velocity 0.8 reads about -16 LUFS short-term at most, give or take 2, with a true peak under -3 dBTP, so moving from patch to patch does not jump.
- Reverb and delay are modest by default, their amount on a macro, so the patch is dry enough to mix and still sounds finished when browsing.
- Names describe the sound, as "Warm Saw Pad"; the folder says the category.
- A patch built by hand from parts, beside one built on a kit (a clarinet of breath and tube beside the clarinet kit), shows how to go deeper, and both belong.
- `calmsynth sweep macro N 0..1` shows where each macro stops making a heard difference and where it clips; `calmsynth analyze` gives the loudness.
