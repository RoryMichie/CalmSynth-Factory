# Growl and acid: a study of eight Serum presets

This study takes apart the seven Hypergrowl 2.0 presets (A to G) and BS Expressive Acid, measures what each part does to the spectrum, and rebuilds the growl technique in CalmSynth from nothing. It is the ground for the hypergrowl tutorial and patch family of the dubstep expansion and for an acid bass family. The presets and Serum's tables are paid for: nothing of theirs is in this repository, and the numbers here are measurements and settings, not their content.

Every heard distance is CalmSynth's `compare` or `differ` ("dB apart on average where either is heard"), at C2, velocity 100 of 127, a 4-second note and a second of tail, against Serum 1 played through serum-host, unless said otherwise. Below about 2 dB two sounds read as the same patch; 3 to 5 dB is the same idea with audible differences.

## 1. Summary

* The seven presets are not stages of one chain. They are seven finished instruments built on one playing design, each with its own resampled table or tables (section 2.1).
* The playing design is one retriggered LFO, half a bar long in most, driving ten or more things at once: a window through the table, a state-variable filter's cutoff over 3.6 to 5.2 octaves while its response morphs from low pass through band pass to high pass, the sub's level, two peaking EQ bands moving in opposite directions, and the effects' sends (section 2.2). This is what the removed tutorial lacked most.
* Five of the seven warp the oscillator by the key, through Serum's remap warp with a flat curve and a drawn mod-matrix curve, so that the table's formants fall as the note rises (section 2.4).
* The tables are the record of a detuned unison resampled under a falling ramp. Each table says its unison's spread (equivalent to about 3 to 5 cents, rms, for the main ones), and, through how lumpy its mean spectrum is, roughly how many passes made it (three to five). A falling ramp of two bars holds the table's churn at a fixed point whatever the number of passes (section 3).
* CalmSynth can make the technique. A first table, from a saw, eight copies 4 cents out, a falling 2-bar ramp, and a compressor and clipper in the chain, measured as the preset tables do in its churn, its coherence by band, its odd share, and its lumpiness, but was heard as duller and steadier than preset A's; the chorus-made table of section 3.5 is the one that matches, and tutorials/dubstep essentials/Resampled Growl.md makes it. The growl rig built from scratch plays preset A's own table within 2.3 dB heard of Serum (section 5).
* What CalmSynth lacks is in the importer and the resample defaults, not the engine: Serum's mod-matrix curves are not read (preset A from 4.5 to 1.9 dB heard once one is put in by hand), the band reject's Var is not modulated (preset E from 11.8 to 1.4 with it taken out of both), and Serum's LFO buses are not known (section 8).
* The tables' watery movement comes from a chorus in the resample chain, not from the oscillator's unison. Followed across the frames, the levels of neighbouring harmonics rise and fall together in the presets' tables (a correlation of 0.63 to 0.81), as a comb's notches sliding across the spectrum make them; a unison makes each harmonic flicker alone (0.1), which sounds steadier and duller. A saw resampled four times through Serum's Hyper at seven copies, 19.7 ms deep, 0.09 Hz, matches preset A's table on every wobble measure taken, nearer to it than the other presets' tables are (section 3.5). Presets A, C, D, F, and G keep Hyper set up, and mostly switched off, as a resample chain would leave it.
* BS Expressive Acid responds to nothing a player plays but the notes: velocity, the mod wheel, aftertouch, and pitch bend (beyond its ±2 semitones of pitch) move nothing. Its movement is an eighth-note pluck that restarts with every note, three retriggered patterns a bar or half a bar long, and three macros (section 7). Its worth is not playing expression: it is a very clean and refined implementation of the idea of acid bass, and the acid family is to be built on it later.

## 2. The seven Hypergrowl presets

### 2.1. Seven variants, not seven stages

Each preset carries its own tables, 256 frames each but for two (B's Osc A, an additive table, and the single frames of C's Osc B and F's Osc A). No frame of any table is a resample or copy of a frame of another: the best match of any frame of one table among all frames of another, by correlation of the waveforms, is at most 0.73 (D against G), and that from shared low harmonics only. Every table's first frame holds the onset of a note (a DC offset of 0.02 to 0.035 and a different spectrum), so each is a fresh resample, not a continuation. D carries the same table in both oscillators.

So A to G are seven instruments on one design. What changes between them is the table, the shape and length of the growl LFO, where the window sits in the table, the filter's range and resonance, and which effects ride the LFO.

### 2.2. The playing design

One LFO, retriggered at each note, drives everything. Natural units, converted by Serum's own curves (docs/cli/import.md, section 2):

| Preset | Growl LFO | Table window (frames moved by the LFO, of 256) | Filter cutoff swept | Resonance | Morph (rest + LFO) | Sub (rest + LFO, of the knob) | Glide |
|---|---|---|---|---|---|---|---|
| A | LFO 2, half a bar | 54 | 48 Hz to 1.0 kHz | 0.37 | 0 + 1.00 | 0 + 0.56 | 0.79 s |
| B | LFO 2, half a bar | 91 (Osc B), 115 (Osc A) | 33 Hz to 1.2 kHz | 0.47 | 0.27 + 0.44 | 0.44 + 0.65 | 0.13 s |
| C | LFO 2, half a bar | 63 | 44 to 773 Hz | 0.35, drive 0.83 | 0.29 + 0.47 | 0 + 1.00 | 0.21 s |
| D | LFO 1, half a bar | 25 back (Osc A) | 53 to 626 Hz | 0.34 | 0.09 + 0.86 | 0.20 + 0.52 | 0.05 s |
| E | LFO 2, a quarter bar | 134 (Osc A), 99 back (Osc B) | 49 to 688 Hz | 0.54, 12 dB form | 0.13 + 0.76 | 0 + 0.71 | none |
| F | LFO 2, a quarter bar | 42 (Osc B) | 40 to 957 Hz | 0.43 | 0.25 + 0.44 | 0.19 + 0.57 | none |
| G | LFO 1, half a bar | 44 (Osc A), 52 (Osc B) | 63 Hz to 1.3 kHz | 0.37 | 0.21 + 0.41 | 0.06 + 0.67 | none |

What every one of them does with the LFO:

1. **The table window.** The LFO moves the frame by 25 to 134 frames. Macro 1 (named WT TWEAK in A) moves where the window starts; in E and G it moves Osc A forward and Osc B backward at once, so turning it crossfades two regions. The whole table is kept, not a slice of it.
2. **The filter.** Serum's L/B/H 24 (L/B/H 12 in E): two state-variable stages whose output is a crossfade of low pass, band pass, and high pass by Var. The cutoff rests at 180 to 280 Hz and the LFO moves it bipolar, half its range below and half above, so 1.8 to 2.6 octaves either way, evenly in octaves; on the same stroke Var goes from low pass towards band and high pass. At the LFO's bottom the growl is low-passed near 50 Hz, nearly silent but for the sub; at its top it is band- or high-passed near 1 kHz with a resonant peak at the cutoff. The mouth opening is the cutoff and the morph together: the low harmonics fall away as the peak climbs.
3. **The sub.** Serum's sub (a rounded rectangle in all seven) rises with the LFO, from silent or quiet to its knob's 0.5 to 1.0: it fills the bottom as the filter takes it away.
4. **Two moving bells.** Serum's EQ, both bands peaking at +10 dB or so: the low one rises with the LFO (A: 92 to 507 Hz, Q 1.56), the high one, wide, falls (A: 20 kHz to 6.3 kHz, Q 0.22). They move a second resonance up through the low mids and pull a wide presence boost down, both with the filter.
5. **The effects.** A, F: a delay whose wet falls as the LFO rises (A: 0.73 to 0.01), sixteenth notes band-passed 605 Hz to 1.5 kHz, heard in the gaps between strokes. A, G: a flanging comb (Flg HL6-) whose pitch falls as the LFO rises (A: 416 to 255 Hz). C, D, E: a band reject whose width the LFO narrows, opening the mids as the growl opens (E: the reject spans 85 Hz to 10.7 kHz at rest). E, G: the phaser's frequency (A and D move it too, with the phaser off). D: the chorus's delay, a modulated delay with no depth of its own. Every preset has Serum's multiband compressor and a distortion on (A a hard clip mixed in under the dry, low-passed at 203 Hz).

### 2.3. The growl LFO's shapes

Each is drawn, not a stock wave, and restarts at each note. Places are shares of the cycle, values 0 to 1:

| Preset | Points |
|---|---|
| A | 0 at 0, 1 at 0.053, 0.41 at 0.24, 0.89 at 0.70, 0 at 1: a fast attack, a dip, a second rise, a fall |
| B | 0 at 0, 1 at 0.23, 0 at 1 |
| C | 0 at 0, 1 at 0.65, 0 at 1: a slow rise and a fast fall |
| D | 0 at 0, 0.54 at 0.16, 1 at 0.47, 0 at 1 |
| E | 0 at 0, 1 at 0.70, 0 at 1, a quarter bar |
| F | 0 at 0, 1 at 0.72, 0 at 1, a quarter bar; and LFO 1, half a bar, 0 for the first half and 1 for the second, moving Osc B 59 frames, so the second half of each half bar reads another region |
| G | 0 at 0, 1 at 0.26, 0.72 at 0.50, 0 at 1 |

In Serum's render of A at C2 the growl repeats every second at 120 BPM, two bright strokes to a cycle.

### 2.4. The key warps the formant

A, C, and D modulate Osc A's warp, and B and F Osc B's, from Note#, the key. The warp is Remap 1, and the remap curve is flat: at 0.5 in A, C, and F, at 0 in D, 0.65 in B. Remap 1 reads the wave at the phase

```text
phase read = (1 - a) * R(p) + a * p,      a = 1 - warp knob
```

so with a flat curve R it reads only a share a of each cycle (A: from 0.5 (1 - a) to 0.5 (1 + a)) and jumps back at the cycle's end. The table's features then sit at a times their harmonic numbers: the formants move down by the factor a, and the jump adds a buzz.

The key does not reach the warp in a straight line. Serum's Note# is the key over 127 (measured: a slot from Note# into the coarse pitch moves it 128 (key / 127) times the amount, within a cent at six keys), but the slot in A bends it through a drawn mod-matrix curve, measured through the coarse pitch at sixteen keys:

| Key | C1 (24) | F#1 (30) | C2 (36) | F#2 (42) | C3 (48) | C4 (60) | C5 (72) | C7 (96) |
|---|---|---|---|---|---|---|---|---|
| Warp knob | 0 | 0.21 | 0.42 | 0.63 | 0.81 | 0.84 | 0.87 | 0.93 |

Nothing at C1 and below, rising a third of the knob an octave to C3, then barely moving. The spectral centroid of Osc A alone, through no filter and no effects, at C1, C2, C3: 1.10, 0.90, and 0.61 kHz warped, against 1.15, 1.74, and 2.06 kHz unwarped. So the warp holds the growl's brightness from C1 to C2, where an unwarped table brightens by half an octave, and darkens it above: higher notes keep the weight of low ones instead of thinning. CalmSynth's import does not read the curve (section 8.1).

## 3. The tables

### 3.1. What a resampled table records

Serum resamples by playing F0 for one bar at a rate where a period is exactly 2,048 samples, and keeps period n as frame n (reference/serum-resample.md). So the table is the sound's own time, a period to a frame, 11.73 seconds.

Take one harmonic h across the frames: its value in frame k is a complex number c_h(k). A unison of copies at frequency ratios 1 + d_i adds, at harmonic h, phasors turning h d_i cycles a frame:

```text
c_h(k) = sum over copies i of  A_h * exp(2 pi i (h d_i k + h phi_i))
```

so a harmonic's value decorrelates from frame to frame at a rate proportional to h. Two measures follow:

* **The detune spectrum.** The transform of c_h(k) over k, for each h from 12 to 95, rescaled from cycles a frame to cents by dividing by h, and summed: the distribution of the copies' pitch offsets, as cents. Its root mean square is the table's **equivalent detune**.
* **Coherence by band.** For a band of harmonics, |sum of c(k) c*(k + 1)| over the magnitudes: 1 where neighbouring frames are the same, 0 where they are unrelated.

A falling ramp on the frame through the resample makes pass n play pass n - 1's table back, reversed, at 1 / B of its speed for a ramp of B bars. The old table's offsets are scaled by 1 / B and the new unison's added, independently, so the variance of the offsets after n passes is

```text
V(n) = V(1) + V(n - 1) / B^2
V(infinity) = V(1) * B^2 / (B^2 - 1)
```

For B = 2 the spread converges at 1.155 times a single pass's: after the second pass the table's churn no longer grows. For B = 1 the variance grows as n, which is why a 1-bar ramp turns to noise in a few passes and a 2-bar one does not (reference/serum-resample.md, section 4). Simulated in numpy and made by CalmSynth's own resample, the equivalent detune at passes 1 to 5 of eight copies 4 cents out under a 2-bar ramp is 3.2, 3.1, 3.1, 3.1, 3.1 cents.

So the number of passes cannot be read from the churn. It can be read, roughly, from the **lumpiness** of the mean spectrum: the standard deviation, in dB, of each harmonic's mean power from the mean of its neighbours within half an octave, over harmonics 2 to 128. Each pass multiplies every harmonic by the unison's sum at that harmonic, a random factor fixed by where the copies' phases happened to start, which the upper harmonics average away over 256 periods but the lower ones do not. A saw resampled by CalmSynth with fresh phases each pass measured 0.1, 1.0, 1.4, 1.9, and 2.4 dB at passes 1 to 5.

### 3.2. Each table, measured

Frames 9 to 256 (the first eight hold the onset). Brightness is the mean harmonic by power; the odd share is the odd harmonics' share of the power; h1 is the fundamental's power against the frame's.

| Table | Equivalent detune | Coherence, harmonics 16 to 31 / 64 to 127 | Brightness | Odd share | h1 | Lumpiness | What it is |
|---|---|---|---|---|---|---|---|
| A, Osc A | 3.0 cents | 0.97 / 0.61 | 41 | 0.59 | -7 dB | 1.8 dB | a ramped unison, about four passes |
| B, Osc B | 2.9 | 0.98 / 0.77 | 120 | 0.55 | -9 | 2.1 | the same, its last pass held each old frame for four (section 3.4) |
| C, Osc A | 3.5 | 0.97 / 0.59 | 23 | 0.58 | -8 | 2.2 | a ramped unison, four or five passes |
| D, both | 4.7 | 0.93 / 0.38 | 12 | 0.50 | -10 | 2.0 | a ramped unison, wider, about four passes |
| E, Osc A | 0.7 | 1.00 / 0.98 | 35, rising from 29 to 42 across the table | 0.62 | -7 | 2.7 | nearly no unison; a slowly opening sound (section 3.4) |
| E, Osc B | 2.5 | 0.98 / 0.91 | 15 | 0.15 | -17 | 5.3 | the second harmonic 16 dB over the first |
| F, Osc B | 10.5 | 0.41 / 0.03 | 39 | 0.55 | -10 | 1.2 | copies started together, about 16 cents out, the last pass alone (section 3.4) |
| G, Osc A | 3.1 | 0.97 / 0.58 | 12 | 0.58 | -5 | 1.7 | a ramped unison, three or four passes |
| G, Osc B | 3.9 | 0.97 / 0.53 | 12 | 0.54 | -6 | 1.8 | the same |
| CalmSynth, section 4, pass 4 | 3.1 | 0.97 / 0.54 | 99 | 0.54 | -12 | 1.7 | for comparison: brighter, its fundamental weaker |

Common to the main tables (A, C, D, G, and B's Osc B):

* **The fundamental is kept,** 5 to 10 dB under each frame's power. Nothing took it out.
* **Frames are not brought to their own peaks.** Frame peaks run 0.49 to 1.0 with the table's highest at exactly 1, and each frame's RMS within 1 to 2 dB of the rest: the table was normalized as a whole.
* **Harmonics 1 to 4 do not decorrelate across the whole table;** harmonics past 64 decorrelate within one to three frames. The product of a harmonic's number and the frames it takes to fall to a coherence of 0.5 is nearly constant in each table (about 120 in A, D, and G, 170 in C), as a pitch-proportional cause, a unison, must give.
* **No regular movement across the frames.** Brightness and level wander by a few harmonics and a dB with no period; nothing in the resample swept a filter or moved the sound on a cycle.
* **Even harmonics carry half the power.** A unison adds copies of one wave, and an odd-only wave such as a square stays odd-only through any number of passes and any symmetric clipper. These tables began from a wave with even harmonics, or had something asymmetric in the chain.
* **A gentle slope.** A: octave bands from the fundamental down 0, 0, -9, -14, -14, -19, -24, -26, -31, -41 dB, about 4.5 dB an octave. A plain saw resampled falls 6 dB an octave and loses about a dB at the top each pass to the crossfade between decorrelated frames (-60 dB in the top octave at pass 1, -66 at pass 3); with a multiband compressor and a hard clipper in the resample chain, a saw holds near 4 dB an octave (-33 dB in the top octave at pass 4).

### 3.3. What the measurements say of the procedure

* A unison of a few cents: the equivalent detunes of 3 to 4.7 cents correspond to eight copies about 4 to 6 cents out, Serum's detune knob near 0.2 to 0.25 (200 k^2.5 cents to the outermost copy).
* Fresh random phases each pass, or copies started together but many passes: within each main table the coherence is the same from the first frames to the last, where a single pass of copies started together makes fringes that fan out from frame 1 (section 3.4, F).
* A falling ramp of about two bars: a 2-bar ramp at 4 cents measured coherences of 0.99, 0.97, 0.90, 0.68, and 0.12 in the bands from harmonic 8 to 255; a 1-bar ramp at 2 cents, of the same equivalent detune, 0.99, 0.98, 0.93, 0.72, and 0.41, further from A's 0.99, 0.97, 0.88, 0.61, and 0.22. The evidence for 2 bars over 1 is this shape, and it is modest.
* Three to five passes, by the lumpiness.
* A brightening chain in the resample: a multiband compressor (as Serum's OTT setting) and a clipper reproduce the slope; a bare saw does not.
* A source with even harmonics: a saw fits; a square does not.

### 3.4. The other tables

* **B, Osc A** is additive, not resampled: odd harmonics from the third, each at the same level, added one every 16 frames, the third alone at frame 2 and the third to the 31st at frame 256, no fundamental. B plays it at -36 dB at rest, the LFO raising it to about -17 dB at the top of each stroke.
* **B, Osc B** changes in steps of four frames: the frame-to-frame difference is 3.1 times its mean at every fourth frame and a third of it between, with the unison's small drift inside each step. Its last pass read the table before it at a quarter of a frame a period, one old frame to four new ones, without crossfading: a ramp over 4 bars on a stepped table, or a table of 64 frames.
* **E, Osc A** has nearly no detune (0.7 cents, one peak in the detune spectrum at -0.4 cents, a pitch offset more than a unison) and brightens steadily from 29 to 42 harmonics across the table: one pass of a sound opening slowly, or a unison detuned by about a cent.
* **F, Osc B** shows fringes that fan out from the first frame along curves of h k = constant: the beating of copies that started together, which only the last pass of a resample can show at its start. About 16 cents out, its lumpiness 1.2 dB: two or three passes before it.

### 3.5. What makes a table watery

Preset A's table was heard as much more watery than the unison-made table of section 4.2, which was steadier and duller, though the two agree on the measures of section 3.2. The difference is in how each harmonic's level and phase wobble from frame to frame, measured on frames 9 to 256 for each band of harmonics: the depth of the level's wobble across the table (its standard deviation, dB), the level's change from one frame to the next (dB), the phase's change from one frame to the next once its steady drift is taken out (radians), the centroid of the level wobble's spectrum over the frames (cycles per table), and the correlation between neighbouring harmonics' level series.

| Table | Level depth, harmonics 2 to 7 | Level depth, 16 to 31 | Level step, 64 to 127 | Phase step, 64 to 127 | Wobble rate, 64 to 127 | Neighbours, 32 to 63 | Distance from A |
|---|---|---|---|---|---|---|---|
| A | 0.7, 2.7 dB | 10.0 dB | 6.3 dB | 1.04 rad | 32 | 0.64 | 0 |
| C | 0.7, 5.8 | 12.6 | 6.3 | 1.13 | 27 | 0.67 | 0.65 |
| D | 0.9, 1.8 | 10.4 | 7.9 | 1.33 | 34 | 0.81 | 0.65 |
| G, Osc A | 0.4, 2.1 | 11.9 | 5.6 | 1.01 | 25 | 0.63 | 0.59 |
| Unison of 8, random phases, 4 passes (section 4.2) | 6.6, 8.9 | 9.6 | 6.2 | 1.13 | 41 | 0.09 | 1.40 |
| Unison of 8, copies started together, 4 passes | 7 to 13 | 13.9 | 6.8 | 1.26 | 35 | 0.34 | 1.52 |
| Hyper alone at the settings A keeps (0.044 Hz), 3 passes | 0.5, 1.5 | 10.0 | 3.6 | 0.52 | 17 | 0.75 | 1.46 |
| Hyper at 0.09 Hz, 19.7 ms, 7 copies, 4 passes | 0.4, 3.9 | 11.2 | 6.0 | 1.01 | 26 | 0.66 | 0.39 |

The distance is the root mean square, over the bands from harmonic 4 to 127, of the log ratios of the first four measures and four times the difference of the neighbours' correlation. Against C, D, G, and G's Osc B the chorus-made table stands 0.45 to 0.83 from each, where they stand 0.37 to 0.93 from each other and the unison-made table 1.5 to 1.8.

What separates them:

* **Neighbouring harmonics move together** in the presets' tables (0.63 to 0.81) and alone in a unison's (0.09 with fresh random phases). A unison sums copies whose phases at harmonic h are h times their starting phases, which from one harmonic to the next are unrelated; a chorus sums copies of the sound delayed by milliseconds, a comb whose notches are spaced in hertz, at F0 several harmonics apart (a delay of 5 ms puts them 9 harmonics apart, of 20 ms 2.3), so a notch sliding as the delays swing takes several neighbouring harmonics down together. That is the broad, liquid movement; independent flicker is heard as a steady buzz.
* **The low harmonics stay still** in the presets' tables (0.4 to 0.9 dB of wobble at harmonics 2 and 3) and wobble 6 to 13 dB in a unison's, where a few copies' sum at a low harmonic depends on where their phases happened to start. A chorus's delay changes move a low harmonic's phase very little.
* **The wobble's speed** is set by the chorus's rate: at the 0.044 Hz that A keeps on its switched-off Hyper the level and phase steps were half A's; at 0.09 Hz they match. Whether CalmSynth's unison effect runs at half Serum's rate for the same knob, or the rate was changed after the table was made, is not known.

The presets keep the evidence: A, C, and D have Hyper at seven copies with its detune and rate set (A 19.7 ms, C 20.4, D 12.4 ms) and its wet at 0 or switched off; G keeps it at 33.8 ms with retrigger; F keeps a detune of 21.4 ms with its copies at 0. A chorus used to make the table and turned off to play it leaves exactly this. A and D also play their tables on a single oscillator copy, consistent with no unison in the resample.

Passes still count: at 0.09 Hz the distance from A falls from 0.94 after one pass to 0.32 after four and rises again to 0.69 after six, the wobble slowing as each pass replays the last at half speed, and lumpiness reaches A's 2.0 dB at four.

## 4. The technique, step by step

Each step with what it does to the spectrum and why it is there. The commands are calmsynth batch lines: put them in a file and run `calmsynth --patch growl.calmsynth batch <file>` on a patch made by `calmsynth new growl.calmsynth`, or run them one by one. They were run so, in this order, for every number in section 5.

### 4.1. The source and the resample chain

This section and the next make the first, unison-made table, which measures right in its churn but not in its wateriness (section 3.5); the chorus-made table that replaces it is made in tutorials/dubstep essentials/Resampled Growl.md, sections 1 and 2.

A saw, for its even harmonics. Eight copies 4 cents out from the middle, Serum's linear spacing (detune curve 0), each starting at a random phase, drawn afresh at every resample (random seed by time, with a pre-roll of random length). A saw LFO, synced, a quarter hertz (a cycle in two bars at any tempo), mapped from 1 down to 0 on the frame: the falling 2-bar ramp. A multiband compressor and a hard clipper after the voices, which brighten what the crossfade between frames would dull, and add the harmonics the clipper makes from peaks. The table crossfades between frames, as Serum's does.

```calmsynth
table harmonics WT1 "2 / (pi * h)" --phase 0
setting WT1 interpolation crossfade
setting WT1 unison 8
setting WT1 "detune curve" 0
set WT1 detune 0.04
setting WT1 "random phase" 1
setting WT1 "random seed" "by time"
insert saw free --name ramp
voicing ramp per-voice
setting ramp retrigger "every note"
setting ramp "tempo sync" on
set ramp frequency 0.25
modulate ramp audio WT1 frame 1 0
insert multiband before master audio --name "resample OTT"
insert "hard clipper" before master audio --name "resample clip"
```

### 4.2. Four passes

Each pass plays the table it has, under the ramp, through the unison and the chain, for a bar of F0, and keeps the 256 periods. Pass 1 makes the churn: each harmonic h beats at h times the copies' offsets, so the top decorrelates within a frame and the bottom hardly at all. Every later pass plays half of the last table backwards at half speed under a fresh unison: the churn stays where it was (section 3.1) and each pass carves a new random lumpiness into the low harmonics, which is what makes the frames sound like different vowels. The table is normalized as a whole, as the presets' are, so its frames keep their levels against one another.

```calmsynth
table resample WT1 --normalize table --pre-roll 2-8
table resample WT1 --normalize table --pre-roll 2-8
table resample WT1 --normalize table --pre-roll 2-8
table resample WT1 --normalize table --pre-roll 2-8
remove ramp
remove "resample OTT"
remove "resample clip"
```

Do not flatten between passes: `table flatten` takes out the lumpiness that the passes are for. Do not take out the fundamental or bring each frame to its own peak: the presets do neither.

### 4.3. The oscillator and the key

One copy now. The warp reads a share of each cycle around its middle, which moves the formants down by that share; the key curve, measured from preset A, leaves the table alone at C1 and below and brings the share down to 0.19 at C3, so higher notes keep the low notes' weight.

```calmsynth
mono retrigger
setting WT1 interpolation crossfade
setting WT1 unison 1
setting WT1 "warp mode" "remap once"
setting WT1 "remap points" 2
set WT1 "remap point 1 start" 0.5
set WT1 "remap point 2 start" 0.5
insert map free --name "key curve"
setting "key curve" entries 4
setting "key curve" lookup linear
set "key curve" "entry 1 in" -69
set "key curve" "entry 1 out" 0
set "key curve" "entry 2 in" -45
set "key curve" "entry 2 out" 0
set "key curve" "entry 3 in" -21
set "key curve" "entry 3 out" 0.81
set "key curve" "entry 4 in" 58
set "key curve" "entry 4 out" 1
modulate note key "key curve" in -69 58
modulate "key curve" out WT1 warp 0 1
```

CalmSynth's spectral warp "vocode" holds formants in hertz as the key moves, without the remap's jump at the cycle's end; it is the cleaner way to the same end, and a choice for the tutorial (section 9).

### 4.4. The growl LFO and the drift

Preset A's shape: a fast stroke to the top, a dip, a second rise, a fall, half a bar, from each note. It moves the window 54 frames (0.211 of the table). A second, slow MSEG rises through half the table over two bars, so held notes travel on to new vowels.

```calmsynth
insert mseg free --name "growl"
voicing growl per-voice
setting growl range "0 to 1"
setting growl retrigger "every note"
setting growl "tempo sync" on
setting growl "edge smoothing" none
setting growl points 5
set growl "point 1 start" 0
set growl "point 1 length" 0.0533
setting growl "point 1 curve" curved
set growl "point 1 halfway" 0.288
set growl "point 2 start" 1
set growl "point 2 length" 0.1867
setting growl "point 2 curve" linear
set growl "point 3 start" 0.406
set growl "point 3 length" 0.4578
setting growl "point 3 curve" curved
set growl "point 3 halfway" 0.254
set growl "point 4 start" 0.888
set growl "point 4 length" 0.3022
setting growl "point 4 curve" curved
set growl "point 4 halfway" 0.722
set growl "point 5 start" 0
set growl "point 5 length" 0.00001
insert mseg free --name "drift"
voicing drift per-voice
setting drift range "0 to 1"
setting drift retrigger "every note"
setting drift "tempo sync" on
setting drift "edge smoothing" none
setting drift points 3
set drift "point 1 start" 0
set drift "point 1 length" 4
setting drift "point 1 curve" curved
set drift "point 1 halfway" 0.724
set drift "point 2 start" 1
set drift "point 2 length" 0.00001
set drift "point 3 start" 0
set drift "point 3 length" 0.00001
modulate growl audio WT1 frame 0 0.211
modulate drift audio WT1 frame 0 0.52
```

### 4.5. The filter and the voice

The table 10.4 dB down into the filter, as Serum's oscillator level is, since the filter's input is a soft clip and its saturation is part of the sound. Two state-variable stages, their response a morph of low, band, and high pass, the cutoff from 48 Hz to 1 kHz evenly in octaves through a function, the morph from low pass to high pass, both on the growl. The first stage's Q of 2.3 puts a peak at the cutoff that climbs with the stroke; the second's 0.95 steepens the slopes. A voice sum at full level, an envelope that sustains.

```calmsynth
insert gain before "voice sum" audio --name "table level"
set "table level" dB -10.4
insert chamberlin before "voice sum" audio --name "growl filter"
insert chamberlin before "voice sum" audio --name "growl filter 2"
setting "growl filter" response "low band high"
setting "growl filter 2" response "low band high"
set "growl filter" Q 2.3
set "growl filter 2" Q 0.95
set "growl filter" cutoff 0
set "growl filter 2" cutoff 0
insert function free --name "cutoff curve"
setting "cutoff curve" formula "48 * 2 ^ (4.38 * x)"
modulate growl audio "cutoff curve" x 0 1
modulate "cutoff curve" out "growl filter" cutoff 48 1000.3
modulate "cutoff curve" out "growl filter 2" cutoff 48 1000.3
modulate growl audio "growl filter" morph 0 1
modulate growl audio "growl filter 2" morph 0 1
insert envelope free --name "amp"
voicing amp per-voice
set amp attack 0.036
set amp release 0.015
set amp sustain 1
set amp "attack halfway" 0.266
modulate amp level "voice sum" amplitude 0 1
set "voice sum" amplitude 1
```

### 4.6. The sub

A sine the growl opens, adding to an amplitude that rests at 0, under the envelope, and joined after every effect so the compressor and the clipper never touch it.

```calmsynth
insert sine free --name "sub"
voicing sub per-voice
setting sub "key tracking" 1
setting sub "edge smoothing" smooth
insert gain free --name "sub level"
voicing "sub level" per-voice
connect sub audio "sub level" audio
set "sub level" amplitude 0
modulate growl audio "sub level" amplitude 0 0.112 --name "sub swell"
combines "sub swell" adds
modulate amp level "sub level" amplitude 0 1 --name "sub env"
combines "sub env" multiplies
```

### 4.7. After the voices

The three-band compressor at preset A's settings, the two bells moving opposite ways, an output gain, and a hard-clipped copy low-passed at 203 Hz mixed in under the dry: saturation of the bottom alone.

```calmsynth
insert "three band" before master audio --name "OTT"
set OTT "low threshold" -25.5
set OTT "mid threshold" -27.4
set OTT "high threshold" -37.9
set OTT ratio 4
set OTT attack 0.09
set OTT release 0.09
insert bell before master audio --name "low bell"
set "low bell" gain 10.5
set "low bell" Q 1.56
set "low bell" frequency 0
insert function free --name "low bell curve"
setting "low bell curve" formula "93 * 5.47 ^ x"
modulate growl audio "low bell curve" x 0 1
modulate "low bell curve" out "low bell" frequency 93 508.7
insert bell before master audio --name "high bell"
set "high bell" gain 10.7
set "high bell" Q 0.22
set "high bell" frequency 0
insert function free --name "high bell curve"
setting "high bell curve" formula "20000 * 0.314 ^ x"
modulate growl audio "high bell curve" x 0 1
modulate "high bell curve" out "high bell" frequency 6280 20000
insert gain before master audio --name "output"
set output dB 8.8
insert "dry wet" before output audio --name "clip mix"
insert "soft clipper" free --name "clip"
setting clip shape hard
set clip drive 12.35
connect "high bell" audio clip audio
insert chamberlin free --name "clip low pass"
set "clip low pass" cutoff 203
set "clip low pass" Q 0.733
connect clip audio "clip low pass" audio
insert gain free --name "clip level"
set "clip level" dB -12.04
connect "clip low pass" audio "clip level" audio
connect "clip level" audio "clip mix" wet
set "clip mix" "dry level" 0.80
set "clip mix" "wet level" 0.445
connect "sub level" audio output audio
```

### 4.8. Preset A's other parts

A quiet saw bent by the half-curves warp into the same filter, 22 dB down; a sixteenth-note echo, band-passed 605 Hz to 1.5 kHz, whose wet falls from 0.73 to 0.01 as the growl rises (Serum's mix law: wet sin^2(pi w / 2), dry 1 less its square); a flanging comb before the compressor whose pitch falls from 416 to 255 Hz on the stroke.

```calmsynth
insert wavetable free --name "bent saw"
voicing "bent saw" per-voice
setting "bent saw" "key tracking" 1
setting "bent saw" retrigger "every note"
table harmonics "bent saw" "2 / (pi * h)" --phase 0
setting "bent saw" "warp mode" "half curves"
set "bent saw" warp 0.9
set "bent saw" phase 0.658
insert gain free --name "bent saw level"
voicing "bent saw level" per-voice
set "bent saw level" dB -22.1
connect "bent saw" audio "bent saw level" audio
connect "bent saw level" audio "growl filter" audio
insert supertap free --name "echo"
setting echo "tempo sync" on
setting echo taps 2
set echo dry -120
set echo "tap 1 pan" -1
set echo "tap 2 pan" 1
set echo "tap 1 time" 0.1242
set echo "tap 2 time" 0.1266
set echo "tap 1 level" 0
set echo "tap 2 level" 0
set echo "tap 1 feedback" -146
set echo "tap 2 feedback" -146
setting echo "tap 1 filter" band
setting echo "tap 2 filter" band
set echo "tap 1 low cut" 605
set echo "tap 2 low cut" 605
set echo "tap 1 high cut" 1479
set echo "tap 2 high cut" 1479
insert "dry wet" before "low bell" audio --name "echo mix"
connect OTT audio echo audio
connect echo audio "echo mix" wet
insert function free --name "echo wet curve"
setting "echo wet curve" formula "sin(pi * (0.651 - 0.579 * x) / 2) ^ 2"
modulate growl audio "echo wet curve" x 0 1
insert function free --name "echo dry curve"
setting "echo dry curve" formula "1 - sin(pi * (0.651 - 0.579 * x) / 2) ^ 4"
modulate growl audio "echo dry curve" x 0 1
set "echo mix" "wet level" 0
set "echo mix" "dry level" 0
modulate "echo wet curve" out "echo mix" "wet level" 0.012736564 0.72839373
modulate "echo dry curve" out "echo mix" "dry level" 0.4694426 0.99983776
insert "feedback comb" free --name "flanger"
setting flanger form flange
setting flanger "loop filter" both
set flanger feedback -0.49
set flanger filter 1.683
set flanger drive 9.16
set flanger dry 0.336
set flanger wet -0.5
set flanger frequency 0
insert function free --name "flanger curve"
setting "flanger curve" formula "416 * 0.6116 ^ x"
modulate growl audio "flanger curve" x 0 1
modulate "flanger curve" out flanger frequency 254.4 416
insert "dry wet" before OTT audio --name "flanger mix"
set "flanger mix" "dry level" 0.628
set "flanger mix" "wet level" 0.609
connect "voice sum" audio flanger audio
connect flanger audio "flanger mix" wet
```

Two cautions found building it: a new patch's voice sum rests at an amplitude of a quarter, which puts the voice 12 dB under the effects' thresholds unless set to 1; and a gain's amplitude multiplies its connections by default, so a modulation meant to open a gain from 0 must be set to add.

## 5. How close CalmSynth gets

### 5.1. The imports

`calmsynth import` of each preset against Serum's render:

| Preset | Heard, as imported | What was found |
|---|---|---|
| A | 4.5 dB | the Note# curve (section 2.4): 1.9 dB with it put in by hand as a map |
| B | 4.8 | Osc B's remap under Note#: 2.9 with the warp off in both |
| C | 6.1 | the band reject's Var: 3.7 with the effects filter off in both; 1.0 with the warp off as well |
| D | 4.8 | the band reject and the warp do not account for it: 5.3 with both off; the top, 2 to 12 kHz, 12 dB quiet on the falling half of each stroke; not found |
| E | 11.8 | the band reject's Var: 1.4 with the effects filter off in both; with the import that now modulates it, 1.2 at C2, 1.3 at C1 and C3, the rest a blip 11 dB louder in the 0.15 s after the key comes up |
| F | 2.5 | |
| G | 1.7 | |

Isolated, preset A's Osc A alone, no filter, no effects: 1.2 dB heard with the warp off in both, 5.2 with the warp as imported. The sweep of the warp against Serum's render at each key put Serum's warp at 0, 0.39, and 0.81 at C1, C2, and C3, which the Note# curve of section 2.4 gives.

### 5.2. Built from scratch

The rig of section 4.3 to 4.8, built by those commands:

| Patch | Against Serum's A | Against the import of A with its curve |
|---|---|---|
| The rig playing preset A's own table | 2.3 dB | 1.1 dB |
| The rig playing CalmSynth's table of section 4.1 and 4.2 | 4.6 dB | |
| The import of A, its table swapped for CalmSynth's | 4.3 to 6.0 dB, by the realization | |
| Two of CalmSynth's tables, made alike with other random phases, against each other in the import of A | 3.4 dB | |

The rig is near the import, so section 4 holds the design. A table made by the same procedure with other random phases is itself 3.4 dB from another, which is the floor for any rebuilt table: the presets' tables are one draw each. Preset A's own table stands 1 to 2.5 dB further from a CalmSynth table than two CalmSynth tables stand from each other, which is the part of the resample chain not known: the exact source and what was in the chain when it was made. CalmSynth's table is brighter than A's (99 harmonics against 41) with a weaker fundamental (-12 dB against -7): the compressor and clipper of section 4.1 brighten more than the presets' chain did, and a gentler chain, or a filter in it, is the next thing to try.

Swapped into the import of A, CalmSynth tables at passes 2 to 5 gave 5.0, 4.9, 6.0, and 4.3 dB heard: no trend with passes, as section 3.1 predicts.

## 6. What the removed tutorial missed

The removed Hypergrowl tutorial (CalmSynth-Factory's history before the commit that removed tutorials/bass/Hypergrowl.md) built a square, ten copies 0.1 semitones out, resampled five times under a 2-bar ramp with `table flatten` after each pass, then took out each frame's fundamental, brought each frame to its own peak, kept frames 100 to 150, and played them with a triangle LFO and a resonant high pass from 100 to 1200 Hz. Against the presets:

1. **The playing design** (section 2.2) was mostly missing. The presets' filter is a state-variable filter whose response morphs from low pass to high pass while its cutoff sweeps 3.6 to 5.2 octaves evenly in octaves, not a high pass whose cutoff moves linearly in hertz. The sub rides the LFO and is not a constant. The two moving EQ bells, the effects that duck or move on the stroke (the echo, the flanging comb, the band reject, the phaser), and the drift through the table on held notes were absent.
2. **The LFO** is a drawn, asymmetric shape with a fast stroke and often a second hump, not a triangle.
3. **The key warp** of section 2.4 was absent.
4. **The table's finishing** was the opposite of the presets': they keep the fundamental, never normalize each frame, keep all 256 frames, and choose the region with a macro.
5. **The source** was a square, which no unison or symmetric clipper can give even harmonics; the presets' tables carry half their power in even harmonics.
6. **The detune** was 10 cents out, about twice the presets' main tables.
7. **Flattening** after each pass takes out the low-harmonic lumpiness that is the passes' work, the thing that makes one frame differ from the next in vowel.
8. **No brightening chain** in the resample: a bare source dulls each pass at the top.
9. **CalmSynth's resample defaults** differ from Serum's in three ways that matter here: each frame is brought to its own peak unless `--normalize table` is given; a unison's random phases are drawn the same every pass unless the random seed is "by time" with a pre-roll (with "by note", the same factor multiplies each harmonic every pass, and by pass 5 a square's third harmonic was 38 dB under the fundamental); and the table interpolates spectrally unless set to crossfade, as Serum's does.

## 7. BS Expressive Acid

### 7.1. The chain

Mono, retriggering, no glide, Serum's default amplitude envelope (attack 0.5 ms, sustain full, release 15 ms).

* **Osc A:** a carried table of 40 frames, each frame a resonant peak baked in: the peak sits on the third harmonic for most frames, moving to the eighth by frame 21 and the tenth and eleventh by frame 37; each frame brought to its own peak. Two copies, random phase, the PWM warp; -11.6 dB at rest.
* **Osc B:** Serum's Analog Acid table, 40 frames, one copy, at full volume.
* **The sub,** rounded, -20 dB at rest, not through the filter; **noise,** silent unless the NOISE macro is up.
* **The filter:** HP 12, a 12 dB high pass into a peak stage; the cutoff rests at 276 Hz, resonance 0.36.
* **The effects:** Serum's tube distortion, drive 0.42, fully wet; a chorus (wet 0.31, depth 0.26); the multiband compressor with 6.5 dB of gain; two EQ bells (the low at +11.8 dB, Q 2.57, moving 163 to 607 Hz; the high moved only by the TREBLE macro); a 6 dB low pass (MG Low 6) as the effects filter, at 2.2 kHz at rest; the dimension at 0.30.

### 7.2. What moves, and at what rate

All at 120 BPM; every LFO restarts at each note.

* **LFO 1, an eighth note, looping:** a jump to 1 and a straight fall to 0, a falling saw. Each eighth it moves Osc A's frame from 12 to 28, Osc B's from 7 to 25, Osc A's PWM warp to 0.18, Osc A's volume up to 0 dB, the sub up to -14 dB, and the high pass's cutoff from 818 Hz down to 95 Hz, evenly in octaves. So every eighth is a pluck: a bright, thin attack whose resonant peaks, the table's and the filter's, fall through the spectrum as the body fills in. `movement` of the render: the mids repeat at 4.00 Hz, 34 dB.
* **LFO 2, a bar, stepped:** eighth-note steps (0, 1, 0.5, 0, then 1 falling to 0.48, 0.48, 0, then 1 falling to 0) into the effects filter's cutoff (down by up to 3 octaves), the noise's pitch, and Serum's LFO bus 1.
* **LFO 3, a bar:** a rhythm of fast spikes into the effects filter's cutoff, bipolar by five octaves either way, and into the noise's level, times the NOISE macro.
* **LFO 4, half a bar:** a curved hump moving the low bell from 163 to 607 Hz and the high bell slightly down.

The low pass of the effects filter, swept between 8 Hz and 13 kHz by LFO 2 and LFO 3, is the rhythmic opening and closing of the top heard across each bar.

### 7.3. The expressive controls

Measured through Serum:

* **Velocity:** nothing. Renders at velocity 40 and 127 are the same to 0.0 dB heard; no slot reads Velo, and Amp. is at rest.
* **The mod wheel, aftertouch, poly aftertouch, MPE:** no slot reads them.
* **Pitch bend:** the pitch alone, 2 semitones each way.
* **Legato and glide:** mono with every note retriggering, no glide; each note restarts all four LFOs, so a note's start places the eighth-note pluck and the bar-long patterns, and holding a note lets them run.
* **Macros:** MONO (at 0) takes out Osc A's random phase and detune and lowers the dimension, for a centred bass; TREBLE (at 1) raises the high bell's gain; NOISE (at 0) lets LFO 3's spikes open the noise.

So the preset answers to when notes begin and how long they are held, and to its three macros; nothing in it follows how hard or how a key is played. Its value is elsewhere: as a very clean and refined implementation of the idea of acid bass, every part of it in its place. The acid family is to be built on it later.

### 7.4. The import

2.9 dB heard at C2. With every effect off in both, 3.3 dB; Osc B alone with the filter 3.2 dB, Osc A alone 5.0. The largest region left is the bass and low mids from 0.25 to 0.5 s into each bar, 12 to 15 dB louder in the import: the second eighth of the bar, where LFO 2's pattern is at its top, and LFO 2 drives Serum's LFO bus 1, which the import does not make. Serum's LFO buses are not known (section 8.3).

## 8. What CalmSynth lacks

### 8.1. Serum's mod-matrix curves

Each slot in Serum has a curve between its source and its destination; the importer takes every slot as a straight line. Preset A's Note# slot bends the key as measured in section 2.4, and with that curve made by hand as a map, A goes from 4.5 to 1.9 dB heard. Neither the curve's place in the preset nor its form is read: the slot record's first word, which reference/serum-preset.md calls perhaps the bend, changes nothing when written (0.14 in A's slot; set to 0, the render was the same). The full state has blocks that differ from the init patch at 33,868 to 34,020 and at the ends of the four other shapes (reference/serum-preset.md, section 2.9) that may hold them. The engine needs nothing new: a map between the source and the knob, as section 4.3 does.

### 8.2. The band reject's Var

The importer makes Serum's Bandreject as a low pass and a high pass apart by 2^w either way of the cutoff, w = 5.333 (0.01 + 0.99 Var) octaves, worked out at the preset's own Var, and leaves out a slot on the effects filter's Var ("FX Fil Var is not made"). In C, D, and E the LFO narrows the reject with each stroke; held at its rest in E it rejects 85 Hz to 10.7 kHz, and the import is 11.8 dB heard from Serum, 1.4 with the effects filter off in both. What it needs: the two cutoffs moved by a map of the Var knob, the low pass's by 2^-w(v) and the high pass's by 2^w(v), as the other modulated knobs are made.

### 8.3. Serum's LFO buses

Host parameters 299 to 314, "LFO Bus 1" to 16, write nothing to the state, and a slot into one is left out. The acid preset's LFO 2 drives bus 1, and the import differs most where that LFO's pattern is high. What a bus does is not known; reading it is the next step for the acid import.

### 8.4. Preset D

D's import stands 5 dB heard from Serum with its band reject and its warp off in both, the top 2 to 12 kHz 12 dB quieter in the import on the falling half of each stroke. Not found; its chorus, dimension, and reverb each taken out in both changed it by under 1 dB.

### 8.5. Reading a table's history

`table history` now reads the measures of section 3.2. Section 3.5 adds what separated a watery table from a dull one, and it belongs there too, as a line or two:

* **Wobble:** for harmonics 2 to 7 and 16 to 31, the depth of each harmonic's level across the frames, in dB (a chorus-made table under 4 and about 10; a unison's 6 to 9 and about 10); for harmonics 64 to 127, the level's step and the phase's step from frame to frame (dB and radians) and the centroid of the level's movement over the frames, in cycles per table.
* **Neighbours:** the mean correlation between the level series of neighbouring harmonics, in each band, worded as broad shapes sliding through the spectrum (near 0.6 to 0.8, a chorus or comb in the chain) or harmonics flickering alone (near 0, a unison).

Computed in scratch by scripts/wobble.py and scripts/score.py, the distance of section 3.5 included, which could be `table history --against <file>`.

### 8.6. Resample defaults

The three defaults of section 6, item 9, are now Serum's: fresh random phases each pass, crossfading, and the whole table normalized. A table made through a free-running chorus wants a pre-roll each pass, and a seed with it where the result must be the same twice, as the tutorial's must.

## 9. Questions for Rory

1. Listen to scratchpad\growl\listen2: 01 (preset A's table swept through in 4 seconds), 02 (the old unison-made table), and 03 (the chorus-made table after passes 1 to 4). Does pass 4 have 01's watery churn? If not, which is nearer: pass 3 or pass 4?
2. The chorus runs at 0.09 Hz, twice what A keeps on its switched-off Hyper. Whether CalmSynth's unison effect runs at half Serum's rate for the same knob can be measured through serum-host; worth doing before the next import-fidelity pass?
3. 07 to 10 are the pack's patches on its phrase at 140 BPM; 11 is Resampled Growl held at C2 beside Serum's A (06). The patch is not a copy of A: it leaves out A's echo and flanger (in the Echo variation), its bent saw, and its glide, and adds a ceiling. Is the stroke right, and does anything A has want to come back?

## 10. Open

* Preset D's remaining 5 dB (section 8.4); B's import with its warp off still stands at 2.9 dB, not looked into further.
* The place and form of Serum's mod-matrix curves (section 8.1) and what an LFO bus does (section 8.3).
* The source wave and resample chain of the presets' tables are inferred, not known: a saw and a compressor and clipper reproduce every measure taken; other sources with even harmonics and other brightening chains would too. B's 4-step table and E's tables were not rebuilt.
* The acid family's tables: Osc A's is a 40-frame table of a resonant peak moving through the harmonics, which CalmSynth can make by `table harmonics` with a peak whose place follows the frame, or by resampling a resonant filter swept across a bar; not yet made.
