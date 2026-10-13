# Modern 808s

A study of the modern 808: the tuned, sliding, saturated sub-bass of trap, drill, and modern hip hop, played as a melody. It is the ground for the Modern 808s expansion. The classic drum-machine kick it descends from is built in tutorials/drum/808 Kick.md; this is the instrument that grew out of it.

Everything here is measured. The sources are 86 distinct Serum 1 presets named as 808s or sold as trap bass (section 1), rendered through Serum itself by serum-host, read parameter by parameter with the serum crate, and measured with `calmsynth analyze`, `compare`, and scripts tracking each partial through time. Pitch is in semitones, levels in dB, times in milliseconds or seconds. Notes are named with C4 as MIDI 60, so F1 is MIDI 29, 43.65 Hz.

## 1. The corpus

88 preset files: every preset in the stash with 808 in its name (less snares, cowbells, and a kick circuit), and the bass and sub presets of the trap folders that are played as 808s. Two are duplicates (a byte-different copy and an older version of another), leaving 86. Twelve are the loose 808 files in the stash's root, whose provenance is unsure; where a finding leans on them it says so. None of the presets, their tables, or their samples may go into anything committed.

Each was rendered at the key that puts its fundamental at F1 (43.65 Hz, or 42.9 Hz in the presets tuned to A 432, section 9), held 2.5 s, released for 1.5 s, at velocity 100, and slides were rendered as overlapping notes through the same host.

## 2. The voice: mono, and how it slides

The 808 is played as a melody line, one note at a time, and its slides are the melody's ornaments. How the slide moves is the most important single fact about the instrument.

### 2.1. What the presets set

| Setting | Count of 86 |
|---|---|
| Mono | 75 |
| Mono with a glide time above 0 | 42 |
| Of those 42, legato (envelopes do not restart on a slide) | 25 |
| Of those 42, retriggering (envelopes and LFOs restart on a slide) | 17 |
| Of those 42, Always (glide even between notes that do not overlap) | 16 |
| Of those 42, Scaled (time per octave rather than per slide) | 0 |
| Glide curve other than straight | 0 |
| Poly | 11, none with glide |

Glide times over the 42: median 81 ms, quartiles 35 ms and 110 ms, from 4.5 ms to 234 ms. Clusters sit at 101 ms (5 presets) and 174 ms (5), the knob values one vendor reuses.

### 2.2. Serum's portamento law

Measured on a sine with every other part of Serum off, by tracking the instantaneous frequency of two-note slides of 1 to 24 semitones, at a glide time of 0.25 s and with Scaled from 22 ms to 498 ms, and at nine curve settings.

* **The shape is a straight line in semitones** (pitch moves at a steady rate on a log-frequency scale), at the curve's middle setting. Halfway in time is halfway in semitones to within 0.3 percent.
* **The time is constant, whatever the interval.** A slide of 2, 7, or 24 semitones at the same knob all arrive in 249 ms. The time is 8 k^5 seconds of the knob k (k = 0.5 gives 0.25 s), as the import already reads it.
* **Scaled** makes the knob's time the time per octave: a 1-semitone slide at 0.25 s took 22 ms, 5 semitones 104 ms, 24 semitones 498 ms. That is a constant rate of 12 / time semitones a second.
* **The curve** bends the line by the same exponential as Serum's LFO and envelope segments (reference/serum-preset.md, section 2.5). With u the share of the glide's time gone and c the curve knob from 0 to 1:

```text
progress(u) = (e^(K u) - 1) / (e^K - 1),   K = 5 ln((1 - c) / c)
pitch(u)    = from + (to - from) * progress(u)
```

Fitted K against that formula: c = 0.1, 11.04 against 10.99; 0.25, 5.43 against 5.49; 0.4, 2.15 against 2.03; 0.6, -2.20 against -2.03; 0.75, -5.46 against -5.49; 0.9, -11.03 against -10.99; the fitted curve within 0.1 percent of the interval at every point. Below the middle the pitch hangs and then rushes into the new note; above it, the pitch leaves at once and settles slowly. At 0 and 1 the glide is a step at the end or the start.

* **Legato** decides what a slide restarts. Legato on, an overlapping note glides and nothing else changes: no envelope restarts, the pitch drop of section 3 does not replay, and the level is steady through the slide. Legato off, the slid note restarts the amplitude envelope, the pitch envelope, and an LFO set to retrigger, while the pitch glides beneath: measured on a retriggering preset, the slid note's pitch jumps 13 semitones above where the slide began and falls back onto the glide within about 100 ms.
* **Always** glides from the last note even when the keys did not overlap. Without it, a note after a gap jumps.

### 2.3. CalmSynth's glide against Serum's

CalmSynth's glide by time (docs/engine/voices.md, section 3.3) is the same law: a straight line in semitones, the same time for every interval. Rendered at 0.25 s from C3 to C4, its progress at each tenth of the glide is within 0.001 of Serum's, halfway at 125.3 ms against Serum's 125.2. Its glide by rate is Serum's Scaled. Its chunking to 32 samples (0.7 ms at 44.1 kHz) is not heard.

CalmSynth's glide also has Serum's curve and Always (docs/engine/voices.md, sections 3.3 and 3.4):

1. **The curve** is the glide's halfway, 0 to 1, how far of the way the pitch has gone halfway through the glide's time, 0.5 straight. It is the same exponential as above: Serum's knob c is a halfway of c^2.5 / (c^2.5 + (1 - c)^2.5), so Serum's 0.25 is 0.06 and 0.4 is 0.27. No preset in the corpus bends its glide, but at slow glides a bend is heard.
2. **Always** glides a note begun after every key was let go from where the last note's pitch was, after a silence of any length, as Serum's does; the note is still a new note, with its envelopes begun.
3. **A pitch drop that replays on a slide.** CalmSynth's envelope has "retrigger on glide", so an envelope used as the pitch drop does what Serum's legato-off does. The MSEG has no such switch: an MSEG pitch drop does not replay on a slide. Building the pitch drop from an envelope (section 3.3) covers both behaviours.

## 3. The pitch drop

The modern 808 begins well above its note and falls onto it within a tenth of a second. It is a punch, not the drum's slow sinking.

### 3.1. Measured

49 of the 86 start more than 3 semitones sharp at 10 ms; 30 start more than 10 semitones sharp. For the 41 whose drop was tracked cleanly, the drop is an exponential in semitones:

```text
pitch offset(t) = D * e^(-t / tau)      semitones above the note
```

fitting within 0.3 semitones RMS for most. D, extrapolated to the onset: median 28 semitones, quartiles 19 and 35. tau: median 39 ms, quartiles 29 and 57 ms. Read at fixed times (median over the 41): 20 semitones at 10 ms, 15 at 20 ms, 5.5 at 50 ms, 1.7 at 100 ms, 0.1 at 200 ms. The time for the offset to halve is 28 to 50 ms in most, up to 184 ms in a few long, swooping drops.

An exponential in hertz (the frequency's excess decaying, rather than the semitones') fits about as well, D 22 to 33 semitones and tau a little shorter; the two cannot be told apart in these renders, and an envelope into a pitch in semitones gives the first.

### 3.2. How the presets make it

65 presets modulate pitch at all; the sources:

* An envelope (Env 2 or 3) with no attack, no sustain, and a strongly bent decay (curve 0.58 to 0.98) onto the oscillator's coarse pitch: 25 presets.
* An LFO in envelope mode, retriggered, jumping to 1 at the start and falling along a bent segment (curve 0.01 to 0.35, the steep end): 40 presets, a few of them looping LFOs for a wobble rather than a drop.
* The depth is most often 24 semitones: a mod slot of 0.1875 onto the coarse pitch, measured as 128 semitones per unit of slot amount (0.1875 gave 24.00, 0.25 gave 32.00). 13 presets use exactly 0.1875.
* The drop goes onto Osc A alone in most; onto the master tune (every oscillator, the sub included) in 22.

### 3.3. Against the drum

Sixteen recordings of the TR-808's kick in the drum machine collection begin 1.7 to 2.4 semitones sharp at 15 ms and are within half a semitone of their pitch, about 50.3 Hz, by 150 ms; the drum's drop is a sinking with the ring's decay. The modern drop is ten times deeper and three times quicker, and the note's pitch is the key's, not a fixed 50 Hz.

In CalmSynth: an envelope, attack 0, sustain 0, decay shape exponential, modulating the oscillators' pitch, adding 0 to D semitones. CalmSynth's exponential decay time is the time to fall 60 dB, which is 6.91 tau: tau = 39 ms is a decay of 0.27 s. Set "retrigger on glide" to choose between the legato and the retriggered slide (section 2.2).

## 4. The amplitude

* **Attack:** median 0.5 ms; 60 of 86 at 2 ms or less, 14 at 10 ms or more (up to 135 ms, a soft swell that hides the pitch drop's click).
* **Held or dying.** 56 hold their level while the key is down (sustain above silence, most at full), and stop when it comes up: their release has a median near 0.1 s, and 19 sit at 14.5 ms, a near-instant stop. 30 decay to silence even with the key held, as the drum does: decay 0.37 to 3.55 s, median about 2 s.
* **Velocity** moves the sound in 3 of the 86. The 808 is played at one level; its dynamics come from note length and the mix.

## 5. The spectrum and the processing

### 5.1. The source

The oscillator is a sine, or nearly: 22 name Serum's Analog_BD_Sin table, and the most common other, Basic Shapes, sits at its first frame, a sine, in 8. 21 add Serum's sub oscillator: 14 a sine (11 an octave below the key, 3 at it), 6 the rounded rectangle, 1 a square. Richer tables (saws, squares, FM tables) are a minority, mostly in section 6's tonal and wide families.

Where the fundamental sits: 67 of 86 put Osc A an octave below the key played, 11 two octaves below, 8 at the key. Each puts the fundamental in 30 to 60 Hz when played in the octave its designer meant.

### 5.2. Saturation

61 of 86 have Serum's distortion on and heard: Tube 22, SoftClip 9, Diode 1 7, Diode 2 5, HardClip 5, Asym 3, Downsample 3, Zero-Square 2, Sin Fold 2, and one each of Lin.Fold, Sine Shaper, and X-Shaper. Drive is often at the knob's top (13 at 100 percent). Its band filter is off in 34 of those, after the shaper in 18, before it in 9.

The voice filter, on in 60, is a low pass well below the harmonics: median cutoff 149 Hz, MG Low 12 the commonest. It sits before the distortion in Serum's chain, so what it does is choose what the shaper is fed, not take harmonics away afterwards.

What the shaping leaves, at 0.5 s into a held F1:

* The fundamental carries nearly all the energy: a low pass at 2.5 times the fundamental keeps all but a median 0.2 dB.
* The loudest harmonic sits a median 12 dB under the fundamental (quartiles about 18 and 6 dB under).
* A symmetric shaper on a sine makes odd harmonics only. 38 of the 79 with harmonics within 40 dB of the fundamental have their odd harmonics 10 dB or more above their even ones, some by 70 dB or more (a pure symmetric clip of a pure sine); 7 lean even (Asym, the diodes on a rich table); the rest are mixed.
* The steady part's crest factor (peak over RMS, 0.3 to 0.8 s) has a median of 4.1 dB, quartiles 2.8 and 5.7. A sine is 3.0 dB and a square 0: the saturated ones sit between, and a few are effectively squares (0.9 dB).
* Over a decaying note the balance of harmonics to fundamental changes in no consistent direction across the presets: the compressor after the shaper holds it in most.

### 5.3. Compression, EQ, and the rest of the rack

* Compressor on in 71: single-band in 37, multiband in 34, the multiband bands mostly at their default levels. It flattens the note's level after the pitch drop and holds the harmonics' level as the note decays.
* EQ on in 57; the effects filter in 44 (MG low passes, 100 Hz to a few kHz).
* Reverb 11, chorus 10, Hyper 5 (with unison, section 6.4), delay 2, phaser 6, flanger 0. The 808 is a dry, mono sound: 63 of 86 have their sides 40 dB or more under the middle, effectively mono, and only 13 have their sides within 15 dB.

### 5.4. Macros

What the four macros move, by slots: the distortion's drive and mix 51; a filter's cutoff (voice or effects filter) 44; the tone (warp, table position) 41; the decay and release 35; EQ 29; the kick layer's level (the noise oscillator) 16; Hyper and the Dimension 21; compression 16. By name: decay, attack, drive or distortion, cutoff, harmonics, tone. The player's controls on an 808 are its length, its grit, its brightness, and its punch.

## 6. Families by mechanism

The families are made by measuring each preset's signature (harmonics, width, the share above 100 Hz) and reading its chain. Most presets combine elements, so a family is the element that defines its sound.

| Family | Count | Median H2 to H5, dB from H1 | Loss through a 100 Hz high pass | Steady crest | Sides under middle | Pitch drop over 3 semitones |
|---|---|---|---|---|---|---|
| Clean sine | 8 | -47, -37, -52, -50 | 27 dB | 3.4 dB | 96 dB | 4 |
| Saturated sine | 51 | -32, -15, -39, -29 | 14 dB | 3.8 dB | 149 dB | 29 |
| Distorted with a clean sub | 11 | -25, -11, -22, -21 | 10 dB | 6.1 dB | 23 dB | 7 |
| Wide (unison or Hyper) | 8 | -26, -13, -32, -20 | 10 dB | 3.6 dB | 12 dB | 7 |
| Tonal (harmonics over the fundamental) | 8 | +2, -4, -15, -9 | 4 dB | 5.3 dB | 192 dB | 2 |

The kick layer (section 6.6) runs across all of them. Sections 6.7 to 6.9 are three further families of the pack, measured on its own patches rather than on the presets.

### 6.1. Clean sine with a pitch drop

A sine and a pitch envelope, nothing else heard: every harmonic 25 dB or more under the fundamental. The cleanest is a sine from Analog_BD_Sin with a 25-semitone drop (tau 45 ms) and a kick-attack sample under it. Through a 100 Hz high pass it loses 27 dB: on a phone it is the click and nothing more. Exemplars: Unison Bass Collection, 808 - Brick Bag; leviathon4, SUB - Regular (no drop).

### 6.2. Saturated sine

The commonest by far: a sine, a pitch drop, and a symmetric shaper (Tube or SoftClip in most), then a compressor. Its signature is the odd series: H3 around 15 dB under the fundamental, H5 around 29, H7 around 39, the evens 30 dB or more further down. Driven to the top, it becomes a rounded square: H3 at -4 dB and H5 at -14 (boomin 808, 808 - Mr. Clean, a 100 percent SoftClip on a sine), crest under 1 dB. Exemplars: Unison Bass Collection, 808 - Ain't No Joke (Tube at 59 percent, 26-semitone drop, crest 1.5 dB over the whole note); 808 - Boom in the stash's root (Tube at 91 percent).

### 6.3. Distorted, with a clean sub

The sub oscillator, a sine, sent past the effects by Serum's Direct Out, under an oscillator that is distorted hard: the fundamental is clean and steady while everything above it is crushed. 12 presets route the sub so; 11 sound this way. The harmonics come up (H3 at -11 dB) without the fundamental being squared off, and the crest rises (6.1 dB), as the clean sine and the distorted layer do not peak together. Exemplars: Unison Bass Collection, 808 - Soul Crusher (Tube at 86 percent with its band filter after it, sub direct, multiband compressor); 808 - Outer Edge.

In CalmSynth the same split is two oscillators into the voice sum, or one oscillator through the band splitter (docs/modules/filters/splitter.md) with the shaper on the upper band only.

### 6.4. Wide

Unison copies (2 to 16) or the Hyper effect on a rich table, with the sub or a mono fundamental beneath: the only family with real width (sides 12 dB under the middle). Exemplars: bangin 808, 808 - Space Bass (four unison copies and Hyper) and 808 - Rulebreaker (Hyper on one oscillator), each with a drop near 40 semitones extrapolated to the onset.

### 6.5. Tonal

A rich table, or a shaper driven so far that the second or third harmonic is as loud as or louder than the fundamental: the note reads as its octave or twelfth, the fundamental under it. Only 4 dB is lost through a 100 Hz high pass, so it plays on any speaker. Exemplars: boomin 808, 808 - So Much Filth (a hard clip, H3 at -2 dB); 808 - Carnage (the third harmonic 20 dB over the fundamental).

### 6.6. The kick layer

24 presets turn on Serum's noise oscillator playing a one-shot kick-attack sample (from Serum's Attacks_Kick and Attacks_Misc folders, or a kick of the designer's own): a click or thump of a few milliseconds at the note's start, over the pitch drop. Macros named transient, snap, or attack usually turn its level. The pack leaves it out (section 10): the kick belongs to the drum track.

### 6.7. The noise-clipped sine

White noise added to the sine before a clipper, not after it. The clipper hears the sum: at the sine's peaks the sum is past the clipping point and the noise on it is cut away with the peak; through the zero crossings the sum is small and the noise passes. So the noise comes out in bursts twice a cycle, in time with the note, and is heard as grit belonging to it. Measured with the sine driven 20 dB into a hard clipper and the noise 20 dB under it, taking the same patch without noise from the result and folding what is left by the sine's phase: the noise is 32 to 44 dB down at the peaks and whole through the zero crossings, 22 dB under the note in all, its centroid near 11 kHz. A soft clipper gates less (28 to 30 dB at the same drive, 7.5 dB at 12 dB of drive, where the noise only swells and dips); louder noise widens the bursts until they meet. The noise lives above 1 kHz, so a small speaker plays it: the patch loses 7 LU through the 100 Hz high pass. tutorials/modern 808s/Noise Clipped 808.md builds it.

### 6.8. High-passed clicks

A train of clicks beside the clean sine, high-passed at 3 kHz, slower than the note: 15 to 25 Hz. The sine stays intact; the clicks add a regular tick above, and the sound then repeats only as often as they do, which the ear takes as a lower, heavier note. Tied to the note at half its rate (a click every second cycle, 21.8 Hz at F1, 16.3 at C1, 32.7 at C2) the train reads better than at a rate of its own, for two measured reasons. Through a 100 Hz high pass the sound repeats every two cycles with an autocorrelation of 0.80, a clean pulse an octave under the note, where clicks at a fixed 20 Hz, which shares no ratio with the note, repeat only loosely (0.25 to 0.35 at 100 ms), a wobble. And a click tied to the note always lands on the same point of the sine, its zero crossing, so the two never add; a free click lands on the sine's peak now and then, and must be 8 to 10 dB quieter for the same peak. The clicks change the sine's loudness by 0.1 LU and cut its loss through the 100 Hz high pass from 20.6 to 14.1 LU. tutorials/modern 808s/Click 808.md builds it.

### 6.9. Phase dispersion

A chain of allpass stages after hard saturation. A clipped sine's harmonics line up at the square's two edges each cycle; 16 stages at 1.5 kHz, Q 2, delay the band around 1.5 kHz by about 13.7 ms and scatter the harmonics' phases against the fundamental, 74 degrees RMS. No harmonic's level moves and the loudness does not, but each band now peaks at its own moment in the cycle (on F1, 300 to 600 Hz at 10.7 ms into the 22.9 ms cycle, 1.2 to 2.4 kHz at 5.7, 2.4 to 6 kHz at 17.2, where the square has them all at its edges). A spectrogram with windows shorter than a cycle shows a slanted tick across the bands each cycle where the square had a vertical edge. The crest rises a little, 0.8 to 1.3 dB. As the delay is fixed in milliseconds, it is a different share of the cycle at every key, so the texture changes from note to note: strange, hollow, slightly vocoder-like. Before the saturation or on a transient it does something else, a falling zap at the front of each note as the body is delayed behind the top; that is a lesser use. tutorials/modern 808s/Dispersed 808.md builds both. The heard-difference measure, which compares levels by band, scores dispersion after saturation as almost no change (0.2 dB): what it changes is time within each cycle, which only listening judges.

## 7. Mixing: the fundamental, the harmonics, and small speakers

* **The fundamental dominates** every family but the tonal one: the energy above 2.5 times the fundamental is a median 0.2 dB of the whole.
* **Through a 100 Hz high pass** (24 dB an octave, as a phone or laptop speaker rolls off), the steady part of the note loses a median 13 dB of RMS (quartiles 17 and 8 dB). In loudness, which already discounts the sub, four exemplars levelled to -16 LUFS fall to -23.3 (clean), -22.7 (saturated), -20.3 (clean sub under a distorted layer), and -19.8 (near-square). What survives the high pass is the odd harmonics from 130 Hz up and the click.
* **The harmonics that carry it** are H3 and H5 (130 to 220 Hz at F1), at -11 to -15 dB from the fundamental in the saturated and split families.
* **Loudness and peaks:** levelled to -16 LUFS integrated, the exemplars' phrases peak between -13 and -7 dBTP, and a bare sine at 43 Hz at -11: the loudness meter discounts the fundamental that carries the peak. The peak-to-short-term-loudness ratio has a median of 8.6 dB, quartiles 6.8 and 12.4.
* **Across the keyboard:** nothing in the presets compensates for the key except 10 with the filter's key tracking and a handful of key slots on LFO rates. A note an octave up has the same harmonic recipe an octave up.

## 8. What CalmSynth has, and lacks

Every element is in CalmSynth, the glide's curve and Always among them.

| Element | Serum | CalmSynth (docs/modules) |
|---|---|---|
| Sine source | Analog_BD_Sin, Basic Shapes frame 1, sub sine | VA oscillator sine, or the wavetable oscillator's default sine (oscillators/va.md, wavetable.md) |
| Rich source, tonal family | wavetables | wavetable oscillator with any table; `table harmonics` for a measured spectrum |
| Pitch drop | Env 2 or an LFO in envelope mode onto coarse pitch | envelope, exponential decay, into the oscillator's pitch adding semitones (modulators/envelope.md) |
| Glide, straight, by time or rate | portamento, Scaled | mono glide by time or by rate, the same law to 0.1 ms (docs/engine/voices.md, section 3.3) |
| Legato or retriggered slide | Legato switch | envelope "retrigger on glide" |
| Glide between notes that do not overlap | Always | glide always (docs/engine/voices.md, section 3.4) |
| Glide curve | Curve knob | the glide's halfway (docs/engine/voices.md, section 3.3); unused in the corpus |
| Pitch drop replaying on a slide, from an LFO shape | retriggered LFO, legato off | not on the MSEG; use an envelope |
| Saturation | Tube, SoftClip, Diode, HardClip, Asym and the rest | distortion, with Serum's shapes by name (distortion/distortion.md) |
| Clean sub past the effects | sub Direct Out | a second oscillator into the voice sum, or the band splitter with the shaper on the upper band (filters/splitter.md) |
| Low pass before the shaper | voice filter, MG Low 12 | ladder, digital ladder, core filter (filters/) |
| Compression | Serum's compressor, multiband | compressor, three-band compressor (Serum's), multiband compressor (effects/) |
| Width | unison, Hyper | wavetable unison, unison effect (effects/unison-effect.md) |
| Kick layer | noise oscillator with a kick-attack sample | mallet into a band pass, or noise under a short envelope; a sampler with a sample of the factory's own |
| EQ | EQ | EQ bands (filters/eq.md) |

As a check of the whole chain, `calmsynth import` of all 88 files rendered against Serum at their F1 note came within a median 1.9 dB heard (quartiles 1.1 and 3.8). The furthest apart lean on the Downsample and Sin Fold distortions, an LFO moving the distortion's band filter (not made by the import), and table warps; none of these is central to the instrument.

## 9. Tuning

31 of the 86 carry an A 432 Hz tuning file, every note 31.8 cents flat (the import reads it as a pitch offset of -0.3177 semitones): 10 of the 12 loose root files, every preset in bangin 808, 7 of the 10 in boomin 808, and 4 from two other folders, the products of one or two vendors. The rest are at A 440. The pack is at A 440; this finding leans partly on the root files.

## 10. The pack's rules

* **Legato is the default.** A key pressed while another is held glides to it and restarts nothing: no envelope, no pitch drop. Plain legato is by far the commonest way 808 lines are played, and a slide is an ornament of the line, not a new note. A pitch drop that replays on slides is a variant, Sine 808 Retrigger.
* **Straight glides, 80 ms.** Every gliding preset measured glides in a straight line in semitones, for a median of 81 ms. A bent glide or Always is a variant, made where it is heard.
* **No kick layer.** The kick belongs to the drum track: a kick inside the 808 fights the one the producer chose, and cannot be moved, tuned, or left out apart from the bass.
* **The key played is the key heard.** No patch sounds an octave under its key, so a line written in the piano roll sounds where it is written; the 808's range is then the keys C1 to C3 or so, fundamentals of 33 to 130 Hz.
* **A 440.** The presets tuned to A 432 are a vendor's choice; the pack plays in tune with everything else.

## 11. Open

* Serum's legato-off slide was measured restarting envelopes and a retriggered LFO; whether it restarts an LFO not set to retrigger is not measured.
