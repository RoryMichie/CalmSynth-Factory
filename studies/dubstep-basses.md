# Dubstep basses: a measured study of 794 Serum presets

This study finds out what the modern dubstep bass is made of: how its sound is built, what moves in it and at what rate, and what the chain after the voices does to it. It counts the settings of 794 bass presets, renders every one through Serum, measures the spectra, and takes each preset's moving parts out one at a time to find which part makes the movement. It is the ground for the Dubstep Essentials expansion: section 9 says what CalmSynth has to build each family and what it lacks.

The presets and Serum's tables are paid for: nothing of theirs is in this repository, and the numbers here are settings and measurements, not their content. Preset names are given so that a reader with the stash can open them; folder names are given only as paths.

The seven Hypergrowl presets and BS Expressive Acid are studied in detail in studies/growl-and-acid.md, which this study does not repeat; BS Expressive Acid is counted here among the rest.

## 1. Summary

* **One clock moves everything.** The amplitude envelope is a flat gate (an attack of 0.5 ms or so and full sustain in 86 percent of presets, a release of about 15 ms). The rhythm is one tempo-synced LFO, retriggered at each note, which in a typical preset moves the filter's cutoff, the main oscillator's volume, its wavetable position, the sub's level, and its warp, all at once and in step. LFO 1 alone is the source of 43 percent of the 10,977 mod slots in use (section 3.1).
* **The volume is in the LFO, not the envelope.** In 68 percent of presets the main oscillator's volume knob is at 0 and the LFO raises it; in 67 percent of presets with a sub, the sub's knob is at 0 and the LFO raises it too. The note is chopped into the LFO's rhythm, open for a median 59 percent of each cycle (section 3.2).
* **The rates are a quarter bar and a half bar.** Of the LFOs in use, 36 percent run at a quarter bar, 20 percent at half a bar, 18 percent at a bar, 7 percent at an eighth, and 8 percent at triplet lengths: at 140 BPM, 2.33 Hz, 1.17 Hz, 0.58 Hz, 4.67 Hz (section 3.3).
* **The low end is a separate instrument.** 82 percent of presets have Serum's sub on, nearly always a sine (69 percent) or the rounded rectangle (21 percent), an octave under the note in half of them; 63 percent of those send it straight to the output past the filter and every effect. The sub carries a median half of the sound's power. Where it goes direct, the low end is mono to 26 dB of side under mid, and the processed layer above it is high-passed at a median 110 Hz (section 7.1).
* **Every preset is compressed in three bands.** 94 percent have Serum's compressor on, 82 percent of all presets in its multiband mode, left at its default thresholds and times with the output gain turned up a median 7.5 dB. Measured with and without, it raises the top three octaves by a median 8 to 9 dB, the band from 80 to 160 Hz by 5 dB, and moves the spectral centroid up by a factor of 1.6 (section 7.3).
* **The distortion before it is a peak flattener.** 75 percent have the distortion on, Tube in 55 percent of those, always before the compressor (93 percent). Measured on its own, before the compressor, it lowers the crest factor by a median 1.1 dB and leaves the spectral centroid where it was; at the drives of the hard presets, 0.7 and over, it adds a median 9 harmonics within 40 dB of the loudest, a quarter of them 23 or more, which the compressor then lifts (section 7.4).
* **Families, by what makes the movement.** Taking each preset's modulations out one kind at a time, the part that makes most of the movement in the mids is: shared among several parts in 24 percent; a high pass (most often Serum's high pass into a peak) in 12 percent; a wavetable frame sweep in 10 percent; a low pass wobble in 8 percent; the sub and mid layers' levels trading in 7 percent; a notch sweep in 7 percent; a band pass, phaser or comb in 6 percent; EQ bells sweeping in 5 percent; FM index in 3 percent; little or none of it modulated in 13 percent (section 5).
* **A tone at a fixed frequency.** The tone near F#5 in one FM growl stays between 720 and 870 Hz at five keys from F1 to F3: it is a high pass at Q 3.5 whose cutoff the LFO raises to about 770 Hz, standing up whatever partial of a dense FM spectrum lies there, not a harmonic of the note (section 5.9).
* **CalmSynth has the parts.** The 35 exemplar presets imported into CalmSynth play a median 2.5 dB heard from Serum, 28 of them within 3.5 dB. What is missing is small: a modulated band reject width (45 presets), FM from the sub at depth, and the filter's stereo spread on some types (section 9.3). Serum's poly portamento fans every new note out from the last note's pitch, which CalmSynth's smart poly glide does not do; on a one-note bass line the two differ only in overlap (section 9.4).

## 2. Sources and method

### 2.1. The presets

794 distinct bass presets (by content hash; the folder riddim revilution is a copy of riddim revolution, and 8 presets of another folder were duplicates) from these folders under C:\music hq\sorted serum: VR 2024 Serum Presets (26), VR Serum Presets Vol. 2 (40), Cymatics - Vomit for Serum (41), Cymatics - Outbreak Presets (92), Cymatics - X Serum Presets (22), Cymatics - Helix for Serum (10), Cymatics - Sex Whales Serum Presets (19), Ghosthack - Dubstep Xplosion for Serum (51), Ghosthack - Deathstep Essentials 2 (Presets) (21), Ghosthack - Sounds of Chaos - Tearout (Serum Presets) (40), Ghosthack - Neurotexh (Presets) (20), Ghosthack - Bassquake (Serum Presets) (35), Ghosthack - Bassquake Vol. 2 (Serum Presets) (40), Ghosthack - 100 Serum Bass Patches (100), brutal dubstep and riddim (63), riddim revolution (40), dubstep forment basses (11), serum dubsets (30), Akuma - Dubstep and Trap Vol.1 Serum presets (22), Antidote x Cryate - Pornstep Serum Presets (21), Bass Sherlock Fresh Stuff Dubstep Presets for Xfer Records Serum Vol 2 (15), Nightmares Vol. 1 for XFER Serum (35).

A preset is taken as a bass by its name's prefix (BS, BASS, BA, Bass, WA BASS, SUB) or by a folder that holds only basses. Two folders, Bassquake Vol. 2 and 100 Serum Bass Patches, hold some basses of other genres; they are kept, as they are a fifth of the count and their sounds use the same parts.

### 2.2. Reading the settings

Every preset was read with the serum crate's reader (serum/src/patch.rs), which reads a preset as Serum does: every host parameter rescaled to the current lists, the 32 mod slots, the eight LFOs' points and flags, the effects' order and off flags, the sub's Direct Out, the unison modes, and the tables carried. Knobs are turned into units by Serum's own curves (reference/serum-preset.md, docs/cli/import.md, section 2). Percentages in this study are of the 794 presets unless a smaller group is named.

### 2.3. Rendering and measuring

Every preset was played through Serum itself (serum-host render) for a note of 4 seconds and a second of tail, velocity 100 of 127, at 44.1 kHz and 120 BPM, at the key that puts its lowest sounding part at F1 (43.65 Hz): the sub, or the lowest oscillator that is heard. Each was measured by `calmsynth analyze` and `movement`, and by a script of the study's own for band powers, width by band, and the timbral motion (section 2.4).

Variants were rendered from copies of each preset with one part switched off by its record's off flag or its switch (reference/serum-preset.md, section 2.7): the multiband compressor off (747 presets), the distortion off (595), the sub off (651), and the distortion and compressor both off (545). Each comparison is the full preset against its variant.

LFO rates are given in bars, as Serum's are synced. At 120 BPM a bar is 2 seconds; dubstep sits at 140 to 150 BPM, where a quarter bar is 2.33 to 2.5 Hz.

### 2.4. Finding what makes the movement

A preset's timbral motion is measured on the mids, 250 Hz to 10.5 kHz, in third-octave bands, each 10 ms frame's band levels taken relative to their own mean so that a change of level alone does not count: the motion is the mean, over frames, of the rms distance in dB between a frame's shape and the note's mean shape. A static saw scores 0; a lowpass wobble scores 4 to 8 dB.

For each preset, every mod slot driven by a time-varying source (an LFO, an envelope, chaos) was grouped by what it moves: the wavetable position, the warp (FM index, sync, bends), the voice filter, the effects filter, the EQ, the levels (an oscillator's or the sub's volume), the distortion, the modulation effects (hyper, phaser, flanger, chorus, delay, reverb), and the pitch. Each group was frozen in turn, its destination's knob set to where its modulation sits on average over the LFO's cycle, and the preset rendered again. A group's share is how much of the motion went when it was frozen. A preset belongs to the family of the group whose share is largest, where that share is at least 20 percent and modulation as a whole makes at least 25 percent of the motion; otherwise it is shared, or static.

Groups moved by one LFO in step overlap: freezing one leaves the others moving, so shares do not add up to the whole, and a preset whose movement is made jointly by two parts reads as shared. That is a finding, not a fault (section 5.11).

## 3. The census: how the voice is built

### 3.1. Oscillators and tables

| Part | Presets with it on |
|---|---|
| Osc A | 791 (100 percent) |
| Osc B | 613 (77 percent) |
| Noise | 289 (36 percent) |
| Sub | 651 (82 percent) |
| Voice filter | 733 (92 percent) |

The commonest layouts are A, B, and sub (294), all four (228), A and sub (90), A and B (70), and A alone (48).

Of the 1,404 wavetable oscillators that are on, 52 percent play a table the preset carries rather than one of Serum's own. 248 carry 256 frames, the size Serum's resampler makes; 108 a single frame; 49 two frames. Of Serum's own, Basic Shapes is by far the commonest (175), then Analog_BD_Sin (27) and SAM_Speaks (13).

The oscillators sit an octave below the note in 526 cases, two octaves below in 320, at the note in 255; a fifth or other interval is rare (under 2 percent).

### 3.2. The warp, and FM

| Warp mode | Oscillators | Median knob |
|---|---|---|
| FM from the other oscillator | 384 (27 percent) | 0.29 |
| Off | 230 (16 percent) | |
| Sync | 206 (15 percent) | 0.17 |
| Remap 1 | 86 (6 percent) | 0.29 |
| Mirror | 69 (5 percent) | 0.18 |
| Bend (+, -, +/-) | 160 (11 percent) | 0.14 to 0.36 |
| Asym (+, -, +/-) | 115 (8 percent) | 0 to 0.34 |
| PWM | 32 (2 percent) | 0.24 |
| FM from the sub | 24 (2 percent) | 0.27 |
| others (AM, RM, Flip, Quantize, sync windows, FM from noise) | under 100 together | |

FM is the commonest warp. Of the 328 presets with Osc A frequency-modulated by Osc B, Osc B's volume is 0 in 315: it is a pure modulator, never heard. Osc B sits two octaves above Osc A in 83, three in 69, one in 46, at the same pitch in 41, so the ratio of modulator to carrier is a power of two and the spectrum stays harmonic. Serum's FM is phase modulation of index 16 pi k^4 radians at knob k; at the knob's rest the median index is 0.35 radians, but the warp knob is moved in 289 of the 328 (by LFO 1 in 150 slots, by a macro in 226), and at the top of its modulation the index reaches a median 3.4 radians, a quarter of the presets above 7.5, a tenth above 20.

By Carson's rule a sine carrier phase-modulated at index beta by a modulator of frequency fm spreads over a bandwidth of about 2 (beta + 1) fm. With fm four times the note and beta swept from 0.35 to 3.4, the sound sweeps from a few harmonics to about 35 harmonics of the note: an FM index sweep is a brightness sweep whose sidebands sit on the harmonic series. With a carrier richer than a sine, each of its harmonics grows its own sidebands, which overlap: the result is dense and, at high index, noise-like, which is what the spectrograms show (section 5.9).

### 3.3. Unison

942 of the 1,404 oscillators that are on (67 percent) have one copy. Where there are more, 4 copies are commonest (110), then 2 (73), 16 (49), 7 (46), 3 (45); the detune to the outermost copy is a median 4 cents (a quarter under 0.4 cents, a tenth over 54), and the blend is left at Serum's 0.75. The mode is linear in 440 of 462. A dubstep bass oscillator is mostly a single copy: its width comes from the effects (section 7.2).

### 3.4. The sub

| Measure | Value |
|---|---|
| Sub on | 651 presets (82 percent) |
| Direct Out, of those | 407 (63 percent) |
| Shape | sine 447, rounded rectangle 134, triangle 25, square 22, saw 19, pulse 4 |
| Octave | -1: 327, -2: 198, 0: 90, -3: 21 |
| Knob at 0 and raised by a modulator | 437 (67 percent); by LFO 1 in 337, LFO 2 in 59, a macro in 58 |
| Level, where the knob is above 0 | median -6.1 dB on Serum's sub scale (20 log10 k - 3.64) |
| Sent through the voice filter | 136 (21 percent) |

The sub is gated by the same LFO as the mids in most presets: a riddim's sub drops out where the mids chop, rather than holding under them.

### 3.5. The voice filter

On in 733 presets. Its type:

| Type | Presets | Median cutoff | What it is |
|---|---|---|---|
| HP 12 | 129 | 73 Hz | a 12 dB high pass into a peak at Var (median 223 Hz), reso median 0.38 |
| MG Low 12 | 75 | 103 Hz | the 12 dB ladder low pass, Serum's init filter |
| HN 12 | 43 | 57 Hz | a high pass into a notch at Var (median 1.4 kHz) |
| High 24 | 42 | 54 Hz | a 24 dB high pass |
| Bandreject | 40 | 185 Hz | a low pass and high pass summed, a band cut between |
| Notch 24 | 26 | 280 Hz | a 24 dB notch |
| Cmb -, Cmb + | 32 | 56 and 134 Hz | feedback combs |
| MG Low 24 | 16 | 83 Hz | the 24 dB ladder |
| Reverb, Combs, Allpasses | 41 | 31 to 122 Hz | Serum's comb reverb types |

Every other type has fewer than 13. The cutoff at rest is low (median 92 Hz) because it is the bottom of an LFO's sweep: the cutoff is modulated in 94 percent of the filters on, by LFO 1 in 507 slots, LFO 2 in 113, Macro 1 in 116, Env 2 in only 40. On HP 12 the LFO moves the cutoff by a median 0.37 of the knob (4.2 octaves) and the Var's peak too in 79 of the 129. The filter's key tracking is on in 20 percent.

The voice filter in this genre is mostly not a low pass. The commonest type, HP 12, thins the bottom of the processed layer while a resonant peak above it moves: the sound loses body and gains a moving vowel-like peak at once (section 5.2).

### 3.6. The effects rack

| Effect | Enabled | Heard at rest (wet above 0) |
|---|---|---|
| Hyper/Dimension | 688 (87 percent) | 523 |
| Compressor | 747 (94 percent) | 747; multiband in 652 |
| Distortion | 595 (75 percent) | 568 |
| EQ | 572 (72 percent) | 566 with a gain or a pass filter |
| Reverb | 509 (64 percent) | 254; a macro opens it in most of the rest |
| Effects filter | 389 (49 percent) | 317 |
| Phaser | 326 (41 percent) | 246 |
| Flanger | 246 (31 percent) | 202 |
| Chorus | 178 (22 percent) | 139 |
| Delay | 128 (16 percent) | 72 |

The commonest chains, in rack order, are Hyper, Distortion, Compressor, Reverb (26 presets); Hyper, Distortion, Effects filter, EQ, Compressor (19); Hyper, Distortion, Compressor, EQ (16). Where both are on, the distortion comes before the compressor in 539 of 579. After the compressor come only the reverb, the EQ, or the effects filter: the compressor is last in 191 presets and followed by the reverb alone in 207.

The distortion's modes: Tube 328, SoftClip 79, Diode 2 43, HardClip 41, Asym 30, Downsample 21, Sin Fold 13, Lin.Fold 10; the drive knob median 0.50 (Tube 0.64), the wet at full in more than half. Its filter is off in 391 of 595.

The EQ's low band is a shelf (197), a bell (186), or a high pass (189, median 100 Hz); its high band a shelf (280, median 2 kHz, median +2.5 dB) or a bell (254, median 2.2 kHz). Its frequencies are moved by LFO 1 in 316 slots.

Hyper runs 4 copies in 573 of 688, at its default depth of 10.4 ms in three quarters, its wet at a median 0.19 and on Macro 4 in 142 presets: the width is a control.

### 3.7. The voice

* Mono in 34 percent; portamento in 38 percent, a median 95 ms (a tenth over 1 s).
* Pitch bend range 2 semitones in 74 percent and 12 in 20 percent.
* Velocity is used by 15 slots in all 794 presets: these sounds do not respond to touch.
* Four macros in 74 percent, none in 14 percent. Macros move the warp (440 slots), LFO 1's rate (278), the wavetable position (277), the reverb's wet (273), the cutoff (269), and the hyper's wet, detune, rate, and dimension (about 800 together). By name, the commonest are reverb or room (328), cutoff (129), LFO, speed, rate, or sync (367), timbre (97), hyper or dimension (140), wavetable position (121), FM (98), and "sub osc off" (59).

## 4. The LFO: the rhythm of the sound

### 4.1. Rates

Of the 1,540 LFOs in use as a slot's source:

| Length | LFOs | At 140 BPM |
|---|---|---|
| 1/4 bar | 552 (36 percent) | 2.33 Hz |
| 1/2 bar | 311 (20 percent) | 1.17 Hz |
| 1 bar | 276 (18 percent) | 0.58 Hz |
| 1/8 bar | 114 (7 percent) | 4.67 Hz |
| triplets (2/3, 1/3, 1/6, 1/12 bar) | 118 (8 percent) | 0.88 to 7 Hz |
| free running in hertz | 65 (4 percent) | median 2.2 Hz |
| 2 bars and longer | 54 (4 percent) | |
| 1/16 bar and shorter | 32 (2 percent) | |

The renders agree: where `movement` finds a steady rate in the level, it is 2.0 Hz (a quarter bar at 120 BPM) in 205, 1 Hz in 66, 4 Hz in 66, and 8 Hz in 27; in 317 it finds none, being a single gesture over the note or several rates at once. A macro on the LFO's rate (278 slots) turns the wobble from one length to another in Serum's steps, which is how a producer writes a half-time wobble and its double in one patch.

### 4.2. Modes and shapes

64 percent of LFOs in use restart at each note, 23 percent run on the host's clock, and 13 percent play once as envelopes. Their shapes: a rise and fall of two segments, triangle-like and bent (521); four or five points (467); drawn shapes of six points or more (304); a rising ramp (169); stepped or chopped shapes with three jumps or more (50).

The gating LFOs (those raising a volume that rests at 0) start at 0 in nine of ten and are above half for a median 59 percent of it (a tenth under 34, a tenth over 82): a short rise from silence, a body, and a fall, every quarter or half bar. The LFOs on the cutoff, the wavetable position, and the warp sit a median 0.53 to 0.56 of the way up over a cycle: they spend about as long high as low.

### 4.3. One clock, many destinations

LFO 1's slots go to the cutoff (510), the main oscillator's volume (469), its wavetable position (442), the sub's level (401), its warp (260), the effects filter (199), the filter's Var (197), Osc B's warp, position, and volume (518 together), the EQ's frequencies (316), and the noise's level (162). The median preset has 14 slots in use. The consequence for building: the patch's movement is one MSEG fanned out to five to ten inputs, each with its own depth; the rhythm is shared, the timbre is the sum of what each depth does.

## 5. Families by mechanism

### 5.1. The families measured

By the method of section 2.4, over all 794 presets:

| Family | Presets | Share |
|---|---|---|
| Shared: no single part makes 20 percent of the motion | 192 | 24 percent |
| Static or self-moving: modulation makes under 25 percent of the motion | 106 | 13 percent |
| High pass sweep (voice or effects filter) | 95 | 12 percent |
| Wavetable frame sweep | 79 | 10 percent |
| Low pass sweep | 66 | 8 percent |
| Sub and mid levels trading | 59 | 7 percent |
| Notch sweep | 53 | 7 percent |
| Band pass, phaser, or comb sweep | 44 | 6 percent |
| EQ bells sweeping | 41 | 5 percent |
| FM index | 22 | 3 percent |
| Warp shape or sync | 17 | 2 percent |
| Pitch | 13 | 2 percent |
| Effects (hyper, phaser, flanger) or distortion | 7 | 1 percent |

Across all presets, modulation makes a median 56 percent of the mids' motion (a quarter under 40, a quarter over 72), and the largest single part a median 25 percent. What moves is counted more often than what the ablation credits: the wavetable position is moved by an LFO in 68 percent of presets, a filter cutoff in 87 percent, but the frame sweep is the largest single part in only 10 percent, because it moves in step with the filter and the levels.

The spectral signature of each family, from the renders. Centroid and roll-off ranges are from the 5th to the 95th percentile over the note, in octaves; the harmonic share is the share of power from 100 Hz to 6 kHz within 8 percent of a harmonic of the note; the level range is in dB over 10 ms frames:

| Family | Centroid median | Centroid range | Roll-off range | Harmonic share | Level range | Commonest rate |
|---|---|---|---|---|---|---|
| High pass sweep | 2.2 kHz | 1.6 | 0.8 | 0.28 | 14 dB | 2 Hz |
| Wavetable, all harmonics | 1.6 kHz | 1.1 | 1.0 | 0.44 | 8 dB | 2 Hz, 4 Hz |
| Wavetable, odd harmonics | 1.7 kHz | 1.4 | 0.9 | 0.44 | 11 dB | 4 Hz, 2 Hz |
| Low pass sweep | 850 Hz | 2.3 | 2.7 | 0.44 | 16 dB | 2 Hz, 1 Hz |
| Levels trading | 1.6 kHz | 1.7 | 1.4 | 0.29 | 22 dB | 2 Hz |
| Notch sweep | 2.4 kHz | 1.6 | 1.1 | 0.47 | 9 dB | 2 Hz, 1 Hz |
| Band pass, phaser, comb | 1.9 kHz | 1.5 | 1.2 | 0.27 | 12 dB | 2 Hz |
| EQ bells | 2.4 kHz | 2.5 | 1.5 | 0.23 | 16 dB | 2 Hz |
| FM index | 2.6 kHz | 1.5 | 1.0 | 0.17 | 19 dB | 2 Hz |
| Static | 970 Hz | 0.9 | 0.9 | 0.69 | 5 dB | none |

Read across: a low pass sweep is the only family whose roll-off moves more than its centroid (2.7 against 2.3 octaves), as only it takes the top away; the high pass, notch, and EQ families keep the top and move what is below it. FM sounds have the least power on the harmonics (0.17), being dense; the static family is the most harmonic (0.69), being mostly clean subs and reeses.

The exemplars below were rendered at the key that puts their lowest part at F1, and their spectrograms looked at; the numbers are `movement`'s.

### 5.2. High pass sweep (12 percent)

**Chain.** Serum's HP 12 (a 12 dB high pass into a resonant peak at Var), HN 12 (high pass into a notch), or High 24, its cutoff resting at 50 to 75 Hz and an LFO raising it a median 4.2 octaves, often with the peak or notch moved by the same LFO. The sub goes direct (75 of the 129 HP 12 presets have it so), so only the processed layer thins.

**Signature.** The low mids, 100 to 500 Hz, open and close at the LFO's rate while the top stays: the centroid moves 1.6 octaves but the roll-off only 0.8. With the resonant peak, a band of harmonics a third to half an octave wide is lifted 6 to 12 dB and travels with the cutoff, which the ear takes as a vowel. Exemplar BASS - Haunting Throb (Sounds of Chaos - Tearout): a quarter-bar chop, the level moving 44 dB at 2.0 Hz, the centroid 6.9 octaves from 29 Hz to 2.6 kHz each cycle, 85 percent of all its movement at that rate; under the chop, bands in the low mids fall in pitch through each cycle.

**Exemplars.** BASS - Haunting Throb, BASS - Gutter 2 (Nightmares Vol 1), BASS - Dreaded Bass (Sounds of Chaos - Tearout).

### 5.3. Wavetable frame sweep (10 percent)

**Chain.** One oscillator on a table of many frames, its position moved by the LFO through most of the table (LFO to WTPos at a median 0.53 of the cycle). The tables are of two kinds (section 6).

**Signature.** The harmonics stay on the series while their levels move as the frames do; a resampled table shows a formant, a peak of 15 to 25 dB above the spectrum's slope, moving over 2 to 4 octaves as the frame moves. Exemplar BS Sunny Growl (VR Serum Presets Vol. 2): a rising ramp over half a bar through a 60-frame odd-harmonic table, through a static phaser filter (Phs 48+ at 488 Hz); its mids move 19.6 dB at 1.00 Hz, its centroid 1.5 octaves from 200 to 560 Hz, its sub steady to 3 dB; the spectrogram shows two or three formant bands between 300 Hz and 3 kHz rising and falling together every second.

**Exemplars.** BS Sunny Growl, Bass - predator, BASS - Faint Dusky 2 (Bassquake Vol. 2), Bass - joz.

### 5.4. Low pass sweep (8 percent)

**Chain.** The classic wobble: a saw-like or table source through a ladder low pass (MG Low 12 or 24) or the 12 dB state-variable low pass, the cutoff raised by the LFO from 100 to 400 Hz to the top, with modest resonance (0.1 to 0.5).

**Signature.** The spectrum's top edge moves: roll-off and centroid together, 2.3 to 2.7 octaves; at the bottom of the cycle only the first few harmonics are left. Exemplar Bass - Elephant (Akuma folder): an MG Low 12 at 411 Hz swept bipolar by a half-bar triangle; on the spectrogram four arches a second apart, the harmonics reaching 10 kHz at each peak and falling to under 500 Hz, the sub (a sine at the note) steady beneath.

**Exemplars.** Bass - Elephant, BASS - Wobby, BASS - Dappled Light 01 (Bassquake Vol. 2).

### 5.5. Sub and mid levels trading (7 percent)

**Chain.** No filter or table movement of note: the LFO raises the main oscillator's volume and the sub's in different shapes, so that the balance of low end and mids changes through the cycle.

**Signature.** The largest level ranges of any family (22 dB), the balance of power below and above 150 Hz moving 10 dB or more each cycle. It is the riddim's skeleton reduced to its essence: a sub, a mid layer, and their alternation.

**Exemplars.** BASS - Thunk (Helix), Bass - Autenem (Neurotexh), BASS - Gritty Bassline Crunch (Bassquake).

### 5.6. Notch sweep (7 percent)

**Chain.** Notch 24, Notch 12, Bandreject, BN 12, or PN 12, the notch swept by the LFO, bipolar in 40 percent, over about ±2.6 octaves.

**Signature.** A narrow gap in an otherwise full spectrum travels up and down; on a spectrogram it is a dark V. The centroid moves 1.6 octaves but the level only 9 dB, the least of any modulated family: a notch takes little power. Exemplar Bassline 9 - Notchbass (100 Serum Bass Patches): Notch 24, its centre swept by a quarter-bar LFO from about 1 kHz to 7 kHz and back, a V on the spectrogram at 2 Hz, the harmonics below 1 kHz untouched.

**Exemplars.** Bassline 9 - Notchbass, Bassline 64 - Catacombs 3, Bassline 94 - Crawler.

### 5.7. Band pass, phaser, and comb (6 percent)

**Chain.** A band pass or the peaked blends (B/P/N 24, Band 12 and 24), Serum's filter phasers (Phs 24 to 48), or its combs (Cmb, Flg, Combs), the frequency swept by the LFO.

**Signature.** For a band pass, a resonant region one or two octaves wide carries most of the power and moves; for a comb or phaser, peaks and notches at regular spacing (1/delay apart for a comb) move together, which on a spectrogram is a set of parallel diagonal bands. Exemplar BASS - Cybernetic Bass (Bassquake): B/P/N 24 at 370 Hz swept by a quarter-bar triangle, 14.6 dB of movement in the mids at 2.0 Hz, the centroid 2.2 octaves from 90 to 410 Hz; the spectrogram shows lattice-like bands, the peaks of the blend crossing the harmonics.

**Exemplars.** BASS - Cybernetic Bass, BASS - Snailspeak (brutal dubstep and riddim), BASS - Eerie Submerge (Sounds of Chaos - Tearout).

### 5.8. EQ bells sweeping (5 percent)

**Chain.** The EQ's two bands as bells or shelves, their frequencies moved by LFOs, often in opposite directions (in BS Gnarl Reese LFO 1 raises the low band's frequency and LFO 2 lowers the high band's, at different rates).

**Signature.** Two peaks of 6 to 12 dB moving independently over a full spectrum: a formant pair, a crude vocal tract. The centroid moves the most of any family (2.5 octaves), the roll-off less (1.5).

**Exemplars.** BS Gnarl Reese (VR 2024), BASS - Guts (Vomit), BASS - Ladder To Hell (Outbreak).

### 5.9. FM index (3 percent as the largest part; an FM warp is on in 51 percent)

**Chain.** Osc A frequency-modulated by a silent Osc B two or three octaves up, the index moved by the LFO, usually with a gate on Osc A's volume.

**Signature.** The bandwidth grows and shrinks with the index (section 3.2); the partials stay harmonic but, with a rich carrier, crowd into a dense band, and the harmonic share is the lowest of any family (0.17). Exemplar BASS - Sinister Bass Growl (Bassquake): a quarter-bar gate and index sweep, 35 dB of movement in the mids at 2.0 Hz; on a linear spectrogram the harmonics are dense to the top of the plot at each peak.

**Exemplars.** BASS - Sinister Bass Growl, BS Move 2 and BS Gotta Go Fast (Sex Whales; the latter chopped at 8 Hz, a sixteenth bar).

**The tone near F#5 in BASS - Sinister Bass Growl.** At the top of each stroke this preset sounds a tone near F#5, about 740 Hz. At F3 that frequency is the 17th harmonic of its carrier (Osc A, two octaves down at F1, 43.65 Hz, modulated by Osc B at eight times it), and the 16th, the note's fourth octave, is 36 dB under it; but rendered at five keys the tone does not follow the note. The strongest partials between 500 Hz and 1.1 kHz, averaged over the high part of each LFO cycle:

| Note | Carrier | Strongest partials (dB from the loudest anywhere) |
|---|---|---|
| F1 | 10.9 Hz | 783 Hz at 0, 695 at -3, 860 at -4 |
| A1 | 13.75 Hz | 727 and 754 Hz at 0, 782 at -1 |
| C2 | 16.35 Hz | 865 Hz at 0, 799 at -1 |
| F2 | 21.8 Hz | 762 Hz at 0, 719 at -1 |
| F3 | 43.65 Hz | 741 Hz at -2 (the 17th harmonic) |

Between 720 and 870 Hz in every key, and at F1, A1, F2, and F3 the loudest partial of the whole sound. With the voice filter switched off, the same region falls to 9 to 16 dB under the loudest at every key but F3, where the 17th stays, being the FM's own. With every effect off and the filter on, it stays. So the tone is the voice filter's: Serum's HP 12, a high pass into a peak, here at a resonance of 0.27 raised by the LFO. Followed in CalmSynth's import, its high pass's cutoff rises with each stroke from 150 Hz to 871 Hz in 50 ms and settles from 811 to 755 Hz through the stroke's body, at a Q of 3.4 to 3.6; the peak stage behind it sits at 10 to 70 Hz and does nothing audible. A high pass at Q 3.5 lifts what lies at its cutoff about 11 dB and takes away what lies below, so the band at 750 to 810 Hz is the bottom edge of the sound and its loudest part: a resonance at a fixed frequency, not a harmonic. Its carrier is a rich table two octaves under the note, so there are partials a quarter of the note's frequency apart, and always one at the edge for it to stand up.

The FM is what fills the sound. A sine carrier at f modulated by a sine at r f with index b has partials at 1 and k r plus and minus 1 times f, the k-th pair at the level of the Bessel function J_k(b), and none at the multiples of r; with r = 8, the 1st, the 7th and 9th, the 15th and 17th, the 23rd and 25th. Measured in CalmSynth on two sines three octaves apart, at a depth of 0.6 cycles (3.8 radians) the 15th and 17th stand within 1 dB of the loudest and the 7th and 9th 24 dB under. On a rich carrier each harmonic n is moved n times as far, its sidebands overlap, and the spectrum fills densely, which is what the edge picks from. At F3 the FM's 17th harmonic lands on the edge, which is why the tone is strongest there.

Rebuilt in CalmSynth (tutorials/dubstep essentials/Sideband Growl.md) with a saw carrier two octaves under the note, a sine modulator three octaves above it, and a high pass at Q 3.5 whose cutoff the clock raises from 150 to 740 Hz, the loudest partial between 300 Hz and 3 kHz is at 743, 719, 705, 743, and 742 Hz at F1, A1, C2, F2, and F3. With a sine carrier at the note instead, sparse, it is at 742, 825, 589, 786, and 1571 Hz: the edge needs dense material to pick from.

The tube shaper after FM packs what FM leaves out: every pair's partials differ by even multiples of the carrier, so the shaper's intermodulation lands on the missing even harmonics, which rise from 60 dB under the loudest to 12 to 24 dB under as each stroke falls.

### 5.10. Warp shape, sync, and pitch (4 percent)

Sync swept by the LFO (BASS - Deathtone, riddim revolution: Osc A synced, swept by a quarter-bar ramp, the phaser's frequency on the same ramp, the sub on another; level moving 29 dB at 2.0 Hz, centroid 1.8 octaves from 650 Hz to 2.9 kHz), bends and mirrors moved by the LFO (Death Siren, BASS - Shadowed 06), and pitch dives (BASS - Digital Bass, BASS - Falling). Sync gives a formant at the synced oscillator's own frequency, which rises with the warp while the note stays: a moving resonance made by the oscillator, not a filter.

### 5.11. Shared (24 percent)

The largest group: presets whose movement no one part makes. The commonest pairs of largest parts are the filter with the wavetable (20), the voice filter with the effects filter (18), the filter with the warp (17), and the filter with the EQ (16). These are the sounds that move most (centroid range 1.4 octaves, level range 16 dB) and they are the genre's typical construction: one LFO moving a table, a filter, and a warp at once, each depth giving a part of the vowel.

### 5.12. Static or self-moving (13 percent)

Modulation makes under a quarter of the motion: clean subs, reeses whose movement is their unison's beating, and sustained growls whose table is held. They have the lowest centroid (970 Hz) and the highest harmonic share (0.69).

## 6. The tables

Every table swept by a modulator was taken out of the imported patches and measured frame by frame, by its first 128 harmonics (578 tables of 16 frames or more; 248 of 256 frames, the resampler's size).

### 6.1. Two kinds: odd and full

The share of each frame's power on the odd harmonics splits the tables in two: 240 of 578 (42 percent) have more than 0.8, most of them over 0.9, and 207 lie between 0.4 and 0.6. A table built on a square or pulse keeps its even harmonics nearly empty in every frame however it is processed, as the processing it has been through (filters, phasers, distortion of a symmetric wave) keeps a wave's half-wave symmetry; a table built on a saw has both. The odd tables are the hollow, clarinet-like growls; the full ones are the brassy and vocal ones.

### 6.2. A formant moving through the frames

In each frame, the spectral envelope with its slope taken away has a peak a median 17.7 dB above it (a quarter of tables over 25 dB). Across a table that peak moves a median 3.2 octaves (a quarter over 4.2). The slope itself turns a median 4.2 dB an octave between frames. Neighbouring frames are 4.0 dB apart in harmonic level, rms, against 10 dB for frames drawn at random: a table is a continuous path, so sweeping it moves the formant smoothly. That is what a resampled growl is, a formant's path recorded a period at a time (studies/growl-and-acid.md, section 3).

The median frame is bright, its power-weighted mean harmonic at 6.8 (a quarter over 16), and nearly every frame uses all 1,024 harmonics a frame can hold.

## 7. The mixing chain

### 7.1. The low end

Measured on the renders:

| Group | Presets | Power below 120 Hz (share of all, dB) | Side under mid, 40 to 80 Hz | Side under mid, 640 Hz to 1.3 kHz |
|---|---|---|---|---|
| Sub direct | 407 | -3.0 | 26 dB | 3.6 dB |
| Sub through the rack | 244 | -1.8 | 13 dB | 3.4 dB |
| No sub | 143 | -8.7 | 13 dB | 5.7 dB |

Medians. Rendered with the sub off, the sub's share of the full sound's power is a median -3.0 dB, half of it (a quarter of presets under -6.1, a quarter over -1.7). Taking the sub out changes the bands above 160 Hz by a median 0.5 dB: the sub and the rest barely interact.

Where the sub goes direct, 297 of 407 put a high pass on the rest: the voice filter (127), the EQ's low cut (128), or the effects filter (42). The highest such cutoff in each preset is a median 110 Hz (a quarter under 55, a quarter over 161, a tenth over 249). With the sub an octave under the note at F1, 43.65 Hz, that places the crossover between the sub's fundamental and the mid layer's, at about 2.5 times the sub's frequency. Serum's multiband compressor adds a fixed crossover of its own at 128.3 Hz.

So: a clean sine sub, mono, an octave under the mids, gated by the same LFO, kept out of every effect; the processed layer above it high-passed at about 100 to 160 Hz and wide.

### 7.2. Width by band, and the hyper

| Band | Share of power, median (IQR) | Side under mid, median |
|---|---|---|
| 20 to 40 Hz | -22.7 dB (-29.9 to -17.4) | 15.3 dB |
| 40 to 80 Hz | -3.7 dB (-9.0 to -1.8) | 18.8 dB |
| 80 to 160 Hz | -15.5 dB (-22.4 to -10.0) | 8.1 dB |
| 160 to 320 Hz | -15.1 dB | 5.8 dB |
| 320 to 640 Hz | -14.1 dB | 4.4 dB |
| 640 Hz to 1.3 kHz | -13.0 dB | 3.7 dB |
| 1.3 to 2.6 kHz | -13.2 dB | 3.3 dB |
| 2.6 to 5.1 kHz | -12.0 dB | 3.3 dB |
| 5.1 to 10 kHz | -14.9 dB | 3.5 dB |
| 10 to 20 kHz | -21.6 dB | 4.3 dB |

The octave of the sub, 40 to 80 Hz, holds about 40 percent of all the power; every octave from 160 Hz to 5 kHz holds a nearly equal 3 to 5 percent, a flat spectrum by octaves (pink-like), falling off above 5 kHz. Width grows steadily from the sub up: a side 3 to 4 dB under the mid above 640 Hz is wide. The width is the hyper's: with its wet above 0.05 the side from 1.3 to 2.6 kHz is a median 2.8 dB under the mid, without it 6.7 dB.

### 7.3. The multiband compressor

Serum's multiband compressor (reference/serum-compressor.md) is set alike in nearly every preset: band thresholds at their default in 530 of 652, the threshold knob at a median 0.5 (so the bands turn down above -34, -30, and -36 dB and up below -41, -42, and -41 dB), the ratio 4:1 (435 of 652 untouched), the attack 90 ms (480) and release 90 ms (394) as they come, the mix full. What the designer sets is the output gain: a median +7.5 dB (a quarter over 13, a tenth over 18). Measured with and without (747 presets):

| Band | Level change with the compressor, median (10th to 90th percentile) |
|---|---|
| 20 to 40 Hz | +0.8 dB (-2.7 to +16.1) |
| 40 to 80 Hz | +0.5 dB (-2.2 to +16.2) |
| 80 to 160 Hz | +5.2 dB (-2.2 to +18.5) |
| 160 to 320 Hz | +2.5 dB |
| 320 to 640 Hz | +0.9 dB |
| 640 Hz to 1.3 kHz | +1.0 dB |
| 1.3 to 2.6 kHz | +3.8 dB |
| 2.6 to 5.1 kHz | +7.9 dB (-1.3 to +27.1) |
| 5.1 to 10 kHz | +8.9 dB (-0.7 to +28.7) |
| 10 to 20 kHz | +9.2 dB (-0.7 to +29.4) |

The centroid rises by a median factor of 1.61 (a quarter of presets over 2.28), the level's range over the note narrows by 1.3 dB, and the whole is 1.1 dB louder. The mechanism: the bands' upward compression lifts what lies under about -41 dB by up to 36 dB at 4:1, and Serum's sum adds 4.6 dB to the low and high bands. The quiet top of a filtered or table sound is lifted toward the level of its mids, so that every octave above 160 Hz ends up with nearly the same power (section 7.2). Below 80 Hz little changes, as the sub, direct in most, never meets it.

### 7.4. The distortion

Where the distortion and the compressor are both on (545), the distortion's own work was measured with the compressor off in both renders:

* the crest factor falls a median 1.1 dB (a tenth by more than 5.2 dB; at drives over 0.6, a median 2.1 dB);
* the centroid is unchanged (median factor 1.00, a tenth under 0.91, a tenth over 1.14);
* the share of each octave changes by a median 0.4 dB or less, and the harmonic share not at all.

On a source already dense to the top, a resampled table or an FM spectrum, a tube curve at these drives rounds the peaks and fills the troughs of the wave: the sound becomes denser and louder for its peak, which is what the compressor after it then lifts and levels. With the compressor after it, the distortion's net effect on the finished sound is a median 0.1 dB of level and 0.3 dB of crest. Its spectral effect is heavy only in particular presets: BASS - Haunted Dreams' centroid halves with it (drive 0.94), BASS - Dreaded Synth Heavy's crest falls 8 dB.

In what a producer hears as the sound being finished, more harmonics, the distortion's work is plainer. Counting, in each 100 ms of the held note, the harmonics of the note up to 16 kHz that stand within 40 dB of the loudest, with the compressor off in both renders:

| Drive knob | Presets | More harmonics within 40 dB, median | Upper quartile | Within 60 dB, median |
|---|---|---|---|---|
| under 0.4 | 217 | 0.5 | 5 | 0 |
| 0.4 to 0.7 | 180 | 0.75 | 7 | 1 |
| 0.7 and over | 148 | 9 | 23 | 8 |

Over all 545 the median gain is 1 harmonic within 40 dB (a quarter of presets gain 12 or more, a tenth 37 or more, and a tenth lose 16 or more, where the shaper's own saturation flattens a peaked spectrum). With the compressor after it, as the presets play, the median is 3 more within 40 dB, a quarter 15 or more, a tenth 37 or more. The harmonics above the 20th rise a median 1.6 dB at drives of 0.7 and over, a quarter by 4.8 dB or more. So the distortion's measured work is twofold: on dense sources it rounds the peaks (above), and at the drives the hard presets use it writes in harmonics that were 40 to 60 dB down, which the compressor then lifts into hearing.

In CalmSynth's rebuild of the shared skeleton (tutorials/dubstep essentials/Gated Sub Bass.md), a saw low-passed at 1 kHz has 32 harmonics within 40 dB of its loudest and 65 within 60; the tube shaper alone takes that to 34 and 102, raising the octave from 5 to 10 kHz by 15 dB and the top octave by 20; the compressor alone to 56 and 113; the two together to 87 and 174. Neither does it alone: the shaper makes the harmonics and the compressor brings them up.

The order matters for any filter that cuts a band. A notch swept before the shaper (Serum's voice filter, before the rack) is filled again by it: on a spectrogram of CalmSynth's notch sweep the notch's line is plain with the shaper bypassed and gone with it on at an amount of 0.9, as the shaper writes new harmonics into the gap from the harmonics either side. Placed after the shaper, the notch stays.

### 7.5. Loudness

At Serum's own levels the renders read a median -13.8 LUFS integrated (a tenth under -18.7, a tenth over -9.0), a true peak a median -1.4 dBTP, and a quarter of presets over +0.6 dBTP: they are made to be put through a clipper or limiter. The loudness range over a held note is a median 1.5 LU. The crest factor over the held note, gaps included, is a median 15 dB.

A factory patch is held to about -16 LUFS short-term and a true peak under -3 dBTP (README, section 3): these presets would be brought down a median 2 dB, and those with overs need the master limited or the output trimmed.

## 8. Listening

In C:\Users\Rory\AppData\Local\Temp\claude\c--CalmComputersCentral-repos-CalmSynth\b7ee0645-0377-44ad-a6b3-0ba36ca0b50d\scratchpad\dubstep\listen (a scratch folder, not kept), each levelled to -16 LUFS but for the mix-chain set, which shares the full render's gain so that their differences are heard as they are. Played at the key whose lowest part is F1.

| File | What it shows | Listen for |
|---|---|---|
| 01 lowpass wobble, 1 Hz | section 5.4 | the top edge rising and falling, the sub steady |
| 02 notch sweep, 2 Hz | section 5.6 | a narrow hole travelling, the body untouched; peaks at +0.6 dBFS in the float file |
| 03 frame sweep of a formant table, 1 Hz | section 5.3 | a vowel rising over half a bar on an odd-harmonic table |
| 04 band pass sweep, 2 Hz | section 5.7 | a resonant region moving, little change of level |
| 05 FM index and gate, 2 Hz | section 5.9 | the sound filling to noise at each peak |
| 06 highpass and gate chop, 2 Hz | section 5.2 | the low mids opening and closing under a steady top |
| 07 sync and phaser sweep, 2 Hz | section 5.10 | a resonance rising with the sync |
| 08 EQ bells sweeping, slow | section 5.8 | two peaks moving apart and together |
| 10 mix chain, full | BASS - Haunting Throb as it is | |
| 11 mix chain, multiband compressor off, same gain as full | section 7.3 | duller, quieter by 4 LUFS |
| 12 mix chain, multiband compressor off, matched loudness | section 7.3 | the same, matched in loudness to the full |
| 13 mix chain, distortion off, same gain as full | section 7.4 | 2 LUFS quieter; little change of colour |
| 14 mix chain, sub off, same gain as full | section 7.1 | the mids alone |
| 15 mix chain, sub alone, same gain as full | section 7.1 | the sub, here 15 dB under the mids at its peaks |
| 16 semitone source, Serum preset at F3 | section 5.9 | BASS - Sinister Bass Growl as Serum plays it, unlevelled: the tone a semitone over the note's fourth octave at the top of each stroke |

## 9. What CalmSynth has, and what it lacks

### 9.1. The imports

Each of the 35 exemplars imported with `calmsynth import` and played against Serum at its key: a median 2.5 dB heard apart, 28 of 35 within 3.5 dB (0.5 to 3.4), and five over 5 dB: Bass - Bubble Gum 19.2 (cause not found: two oscillators three octaves down through a 24 dB ladder at 8 Hz, with a triplet LFO), Bass - woob 11.0 (FM from the sub at 0.31 of the knob, past where the import is measured, docs/cli/import.md section 2), BS Gnarl Reese 6.3, Bass - Elephant 5.5 (FM from the sub at 0.35), BASS - Snailspeak 5.4. Over all 794 imports the reports name what is left out (section 9.3); nothing else is.

### 9.2. Building each family from scratch

What each part of the skeleton is in CalmSynth (docs/modules):

| Part | CalmSynth |
|---|---|
| The gate envelope | envelope, attack 0.5 ms, sustain 1, release 15 ms, on the voice sum's amplitude |
| The LFO | MSEG, tempo sync on, retrigger every note, loop; drawn with curved points; its lengths in seconds at 120 BPM (a quarter bar is 0.5 s) |
| The LFO's fan-out | one MSEG modulating five to ten inputs, each its own depth; the volume as a gain's amplitude multiplied from 0 to 1 |
| A rate macro | macro into a map of step lookup, into the MSEG's speed |
| Oscillators | wavetable oscillator; FM by Osc B's audio into Osc A's phase input, or copy FM with unison; sync, bends, mirror, remap as warp modes |
| Tables | `table resample` and `table slice` (the technique: studies/growl-and-acid.md, section 4); formulas for odd tables (`if(h % 2 == 1, ...)`) |
| Sub | a sine VA per voice an octave down, its gain modulated by the same MSEG, routed to the output past the rack |
| Low pass | digital ladder (Serum's MG), Chamberlin filter, ladder, saturating ladder |
| High pass into a peak | two Chamberlin filters in a row, high pass then peak, as the importer builds Serum's HP 12 |
| Notch, band reject, band pass, blends | Chamberlin filter's responses and blends |
| Combs, phasers | feedback comb, stage phaser, comb reverb, distorted comb |
| Formant | vowel filter, formant filter; EQ bells (bell) moved by MSEGs |
| Hyper and dimension | unison effect |
| Distortion | distortion with Serum's shapes, or the tube shaper and its kin |
| Multiband compressor | three-band compressor (Serum's, exact) or multiband compressor (OTT's) |
| Low-end width | width with mono below |
| EQ | bell, low shelf, high shelf, high pass |

Every family of section 5 can be built from these, and the cutoffs swept evenly in octaves need the function between modulator and cutoff (skill, section 5) or a map, as the importer makes them.

### 9.3. What it lacks

Counted over the 794 imports' reports:

* **Serum's polyphonic portamento.** 61 presets (8 percent) are poly with portamento on. What Serum does there is measured in section 9.4; CalmSynth's smart poly glide does something else.
* **The band reject's width modulated.** The import works the Bandreject's width out at the preset's own Var; 45 presets move it (Bandreject in 27 voice filters and 18 effects filters), and Notch 12 and 24's Var in 8 more. A band reject whose two cutoffs take a modulated width is wanted (studies/growl-and-acid.md, section 8.2 measured one preset from 11.8 to 1.4 dB heard with it).
* **FM from the sub at depth.** Matched within 0.3 dB heard at a quarter of the knob and 3 to 9 dB apart beyond; 24 oscillators use it, two of the exemplars among the worst imports.
* **The filter's stereo on combs, phasers, the vowel filter, and the screams**: 38 presets have it set and 12 modulate it.
* **The pitch bend's range up and down apart**: 32 presets.
* **An LFO's delay before it starts**, as Serum begins its cycle after the delay: 14 presets.
* Serum's X-Shaper curves (9 presets) and LFO buses (7 slots).

None of these is needed to build the families of section 5; the modulated band reject is the one worth having for the pack.

### 9.4. Serum's polyphonic portamento, measured

Serum's init patch reduced to its sine sub, poly, its portamento at a glide of 0.93 s, played chord to chord through serum-host, and the pitch of every partial followed in 8192-point windows:

* **A held note, then a chord over it** (C3 held; C4, E4, G4 struck while it sounds): all three new notes start at C3 and glide up together, each to its own key, arriving at the same time. C3 itself is untouched and sounds on until its key is let go.
* **A note, a gap, then a chord** (C3 let go before C4, E4, G4): the first note of the chord jumps to its key; the other two glide up from it.
* **A chord to a chord of as many notes, overlapping** (C3, E3, G3, then D3, F3, A3): every new note starts from the pitch of the note struck last, here G3, and glides to its key; the old chord sounds on under them until its keys come up. Struck in the other order (G3, E3, C3), every new note starts from C3.
* **A bass line, one note at a time, overlapping by 50 ms**: each new note glides from the last, and the last sounds on beside it until its key is let go.

So Serum's poly portamento pairs nothing. Every new note gets a voice of its own, which starts at the pitch the most recently struck voice has at that moment and glides to the new key; old voices stay as they are and end with their keys. Struck at once, a chord fans out from one pitch.

CalmSynth's smart poly glide (docs/engine/voices.md, section 7), in either mode, on the same notes:

* **A held note, then a chord:** the old voice is taken and glides from C3 to C4; E4 and G4 wait until it arrives, then begin. Where Serum fans three voices out from C3, CalmSynth moves one and adds two.
* **A note, a gap, then a chord:** nothing glides, as a chord from silence plays as none; in Serum the chord's later notes glide from its first.
* **Chord to chord:** each old voice glides to the nearest new note, C3 to D3, E3 to F3, G3 to A3, and the old chord stops sounding; in Serum all three fan out from G3 and the old chord keeps sounding under them.

So smart poly glide does not do what Serum does. For the bass lines of this genre, one note at a time, the difference is only the overlap: both glide the new note from the last, and Serum keeps the last sounding until its key is let go, a few tens of milliseconds of two notes in a legato line, where CalmSynth's mono legato glide or smart glide moves one voice. The pack's patches are mono and lose nothing that can be measured on a line. What would differ for chords, if it were wanted: a third mode, "from the last note", in which every new note is a voice of its own starting at the pitch of the most recently started voice, and voices taken by nothing ring on until their keys are let go.

## 10. The pack

Dubstep Essentials (patches/dubstep essentials/, tutorials/dubstep essentials/) is built on these findings. The design decisions it takes from them:

* **Tempo and register.** Voiced at 140 BPM, the clock synced so that it plays as written at any tempo; the lines around F1, the sub and the processed layer both at the note, the layer high-passed at 110 Hz above the sub.
* **The shared skeleton,** in tutorials/dubstep essentials/Gated Sub Bass.md: a gate envelope that only cleans the note's edges; one MSEG for each voice, restarted by every note, synced, a quarter bar long, which moves everything: the layer's level (directly, and through an opening function that shuts the note wherever the clock is at nothing), the sub's level, and a low pass swept five octaves; the sub as a sine straight to the output; the layer through the unison effect, the tube shaper at its full amount driven 9 dB, and the three-band compressor at Serum's resting thresholds with its gain at 13 dB; and a soft clipper and -5 dB as a ceiling for both.
* **The compressor and the distortion in every patch,** the distortion first, as what packs the sound with harmonics (section 7.4).
* **The sub straight out by default,** and through the distortion where that is the sound (Gated Sub Bass Driven).
* **One tutorial a mechanism,** each with a family: the skeleton (gating, the triplet clock, the driven sub, the sub and layer trading); high pass into a peak; the notch, with band pass and comb; odd and full formant tables swept by frame; EQ bells; FM with a resonant edge at a fixed frequency; the ladder wobble.
* **Left for later:** the resampled-growl family, from studies/growl-and-acid.md, which waits on `table resample`.

### 10.1. How hard the presets lean, and the pack against them

Every preset was rendered again on a held note at the key putting its lowest part at F1, and measured as the pack's patches are:

* **centroid travel:** the 95th less the 5th percentile of the centroid (100 Hz to 12 kHz) over 10 ms frames within 30 dB of the loudest, in octaves;
* **band movement:** the same for each band's level, in dB;
* **formant pride:** at the stroke's top (the loudest fifth of frames), how far the strongest partial between 150 Hz and 6 kHz stands above the median of the partials within half an octave of it, in dB;
* **partials:** at the stroke's top, the spectral peaks of 6 dB prominence or more, 50 Hz to 16 kHz, within 40 dB of the loudest.

| Measure | Lower quartile | Median | Upper quartile | Top tenth |
|---|---|---|---|---|
| Centroid travel (octaves) | 0.9 | 1.5 | 2.3 | 3.4 |
| Sub movement (dB) | 8.4 | 15.7 | 23.1 | 30.7 |
| Bass movement | 11.9 | 19.3 | 26.6 | 34.1 |
| Low mids movement | 16.8 | 24.7 | 35.1 | 46.0 |
| Mids movement | 14.9 | 24.6 | 34.8 | 46.6 |
| Upper mids movement | 12.4 | 22.0 | 32.3 | 48.2 |
| Presence movement | 12.2 | 21.1 | 32.8 | 48.2 |
| Air movement | 11.5 | 21.1 | 32.7 | 50.7 |
| Formant pride (dB) | 12.4 | 15.6 | 21.0 | 28.2 |
| Partials within 40 dB | 180 | 306 | 385 | 422 |

As first built, the pack sat under the median in most of these: centroid travel under the median in 14 of 23 patches (0.7 octaves at the least), the mids moving under the median in 20, and every patch under the median count of partials (46 to 253). They were clean basses with a feature, not growls. The pushes that moved them, each said in its tutorial: the layer moved down to the note, doubling the harmonics it has to fill; the shaper at its full amount and 9 dB harder; the compressor's gain from 7.5 to 13 dB; the skeleton's low pass swept five octaves by the clock, and the layer's level falling through each stroke; every family's sweep made wider and its resonance or formant stronger, and the resonant filters moved after the compressor where the compressor had flattened them. After them, centroid travel is at or past the median in 23 of 24 patches and past the upper quartile in 15; the mids move at or past the median in 10 and the upper mids in 11; the partials are at or past the median in 7 and within a fifth of it in 16. Formant pride went the other way, from past the median in 19 of 23 to under it in 22 of 24: the measure is easily high on a sparse spectrum, where a peak has few partials beside it, and falls as the spectrum fills. review.d/dubstep-essentials.md has every patch's numbers before and after.

## 11. Questions for Rory

1. Formant pride: the pack's resonances measure 7 to 13 dB above the partials around them at the stroke's top, against the presets' median of 15.6, now that the spectra are as dense as the presets'. Should the resonances be made louder still, at the cost of more of the sound going into one band?
2. The skeleton's stroke now falls from full to 0.35 through its body, a hit that dies rather than a flat block. Is that the right growl, or should some patches keep the flat gate?

## 12. Open

* The family method credits only the single largest part; a family of pairs (section 5.11) could be read by freezing pairs.
* The spectral envelope's peak, measured on the renders, jumps between the ends of its range on these dense sounds; the tables' formant figures (section 6.2) are from the frames, where it is well defined.
* Bass - Bubble Gum's import is 19 dB heard from Serum, its cause not found.
* The renders are at one key; key tracking (20 percent of filters) and the formant's fall with the key (studies/growl-and-acid.md, section 2.4) are not measured here.
