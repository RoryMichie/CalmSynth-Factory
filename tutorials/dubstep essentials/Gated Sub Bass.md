# Gated Sub Bass

The skeleton of a modern dubstep bass, measured across 794 bass presets (studies/dubstep-basses.md): a clean sine sub under a processed layer at the same pitch, high-passed above it, both opened and shut by one clock that starts again with every note, the layer driven through a tube shaper and then a three-band compressor, and the sub kept out of both. Every other patch of this pack is built on it: what moves in each is one more thing the same clock moves.

Three ideas, each heard on its own:

* **One clock.** In the presets the amplitude envelope does almost nothing: an attack of half a millisecond, full sustain, a release of 15 ms in 86 percent of them. The rhythm is one LFO, synced to the tempo, started again at each note, which moves everything at once. Here it is an MSEG.
* **The level is in the clock.** In 68 percent of the presets the main oscillator's volume rests at nothing and the LFO opens it, so the note is chopped into the clock's rhythm. The sub is opened by the same clock.
* **The sub goes straight out.** In 63 percent of the presets with a sub it skips every effect, so the low end stays a mono sine while the layer above it is distorted, compressed, and widened.

## 1. The layer and the sub

The starting wavetable oscillator becomes the layer: a saw, all harmonics at 1 / h, at the note, as the presets' main oscillators most often sit at the sub's own pitch: with an F1 under it the layer has 366 harmonics below 16 kHz to fill, where an octave higher it would have half as many. A 12 dB low pass, which the clock will move (section 3), darkens it, and a 12 dB high pass at 110 Hz takes away its first two harmonics, where the sub is: in the presets whose sub goes straight out, the layer above it is high-passed at a median 110 Hz. A gain after it is where the clock will open the layer.

The sub is a sine VA oscillator at the note, for each voice, with its own gain. One note at a time, each starting afresh: the line is monophonic, as a bass line is.

```calmsynth
new "Gated Sub Bass.calmsynth"
mono retrigger
rename WT1 layer
table harmonics layer "1 / h"
table rename layer saw
insert "low pass" before "voice sum" audio --name tone
set tone cutoff 0
insert "high pass" before "voice sum" audio --name "low cut"
set "low cut" cutoff 110
insert gain before "voice sum" audio --name "layer level"
set "layer level" dB 12
insert sine free --name sub
voicing sub per-voice
setting sub "key tracking" 1
setting sub "edge smoothing" smooth
insert gain free --name "sub level"
voicing "sub level" per-voice
connect sub audio "sub level" audio
set "sub level" dB -15
```

## 2. The gate envelope

An envelope as the presets have theirs: 0.5 ms up, full sustain, 15 ms down. It multiplies the voice sum, where the layer ends, and the sub's gain. It only makes the note's edges clean; it shapes nothing.

```calmsynth
insert envelope free --name gate
set gate attack 0.0005
set gate sustain 1
set gate release 0.015
modulate gate level "voice sum" amplitude 0 1
modulate gate level "sub level" amplitude 0 1
```

## 3. The clock

An MSEG for each voice, started again by every note, synced to the tempo, giving 0 to 1, its edges unsmoothed as a modulator's should be. Its four points draw one stroke of the bass, a quarter of a bar long at 120 BPM (half a second, which tempo sync makes 0.43 s at 140): up from nothing in 30 ms, falling from full to 0.35 over 200 ms, down to nothing over 170 ms, and silent for the last 100 ms: a hit that dies through each stroke rather than a flat block.

The clock does not open the gains itself. A function between turns it into an opening: `min(1, 10 * x)` is fully open wherever the clock is above a tenth and shut where it is at nothing, and the opening multiplies both gains from 0 to 1. Here the opening keeps the note open for 360 ms of each 500 and shuts it for the rest, as the presets' gating LFOs are above half for a median 59 percent of their cycle. Its use comes in the next tutorials, which redraw the clock as a ramp, a hump, or a fall to move a filter or a wavetable, and keep the chop: wherever the clock comes back to nothing, the note is shut, whatever shape it draws between.

```calmsynth
insert mseg free --name clock
voicing clock per-voice
setting clock retrigger "every note"
setting clock "tempo sync" on
setting clock range "0 to 1"
setting clock "edge smoothing" none
setting clock points 4
set clock "point 1 start" 0
set clock "point 1 length" 0.03
set clock "point 2 start" 1
set clock "point 2 length" 0.2
set clock "point 3 start" 0.35
set clock "point 3 length" 0.17
set clock "point 4 start" 0
set clock "point 4 length" 0.1
insert function free --name opening
setting opening formula "min(1, 10 * x)"
modulate clock audio opening x 0 1
modulate opening out "layer level" amplitude 0 1 --name "layer gate"
modulate opening out "sub level" amplitude 0 1 --name "sub gate"
insert function free --name "tone path"
setting "tone path" formula "200 * 2 ^ (5 * x)"
modulate clock audio "tone path" x 0 1
modulate "tone path" out tone cutoff 200 6400 --name "tone sweep"
set tone Q 2
modulate clock audio "layer level" amplitude 0 1 --name stroke
```

The clock moves the low pass too, as it moves the cutoff in 87 percent of the presets: through `200 * 2 ^ (5 * x)`, 6.4 kHz at the top of each stroke and 200 Hz at its end, five octaves, with a little resonance (Q 2) at the cutoff, so every stroke opens bright and closes dark. The function makes the travel even in octaves, as the ear hears a cutoff. And the clock multiplies the layer's level a second time, directly, as an LFO raises the main oscillator's volume in 68 percent of the presets: the opening shuts the note between strokes, and the stroke's own shape is now heard in its level, which falls 9 dB through the body of each stroke and then away. Without these the patch measured a centroid travel of 0.9 octaves a stroke and its mids moving 15 dB, under the presets' medians of 1.5 octaves and 25 dB; with them, 2.6 octaves, past the presets' upper quartile of 2.3, and 21 dB.

## 4. Width, drive, and the three-band compressor

After the voice sum the layer goes through the rack the presets share, in their order: the unison effect (Serum's Hyper, on in 87 percent of them, four copies, its wet at 0.4, the presets' upper quartile), the tube shaper (Serum's Tube, the commonest distortion, at its full amount and driven 9 dB into it, past the hardest quarter of the presets), and the three-band compressor (Serum's, on in 82 percent of them, at Serum's own resting thresholds of -33.8, -30.2, and -35.5 dB, 4:1, 90 ms each way, its gain 13 dB, the presets' upper quartile). Each is pushed to the upper quartile or past it: these are growls, and the presets that are heard as growls lean on all three. A gain at the end sets the layer's level.

The sub goes to the output beside all this, so nothing in the rack touches it. Last, both meet a ceiling, as the presets' sounds meet a limiter or clipper on the master (a quarter of them peak over 0 dBTP by themselves): the soft clipper, tanh with no drive, which bends only what comes near full scale, and a gain of -5 dB after it, so that no peak passes -3 dBTP. The ceiling and the gain are set to play for all voices: left to follow their inputs, the sub's gain, which is per voice, would make them per voice too, and two voices overlapping as one note fades into the next would each be clipped and then added, past the ceiling.

```calmsynth
insert unison before master audio --name width
set width wet 0.4
insert "tube shaper" before master audio --name drive
voicing drive global
set drive amount 1
set drive drive 9
insert "three band" before master audio --name multiband
set multiband "low threshold" -33.8
set multiband "mid threshold" -30.2
set multiband "high threshold" -35.5
set multiband attack 0.09
set multiband release 0.09
set multiband gain 13
insert gain before master audio --name output
set output dB -3.4
connect "sub level" audio master audio
insert "soft clipper" before master audio --name ceiling
voicing ceiling global
set ceiling drive 0
insert gain before master audio --name trim
voicing trim global
set trim dB -5
```

What each does, measured on the layer alone on a held F1, counting its harmonics (multiples of 43.65 Hz up to 16 kHz) within 40 and within 60 dB of its loudest:

* With neither the shaper nor the compressor, the swept saw has 74 harmonics within 40 dB and 146 within 60.
* The tube shaper alone writes harmonics in above the low pass's edge as it closes: 126 and 364, every harmonic up to 16 kHz within 60 dB. This is the packing a producer hears as the sound being finished.
* The three-band compressor alone lifts what is quiet: 96 and 196.
* Both, in this order: 215 and 366, the centroid from 410 to 625 Hz. The shaper makes the harmonics and the compressor brings them up to where they are heard; neither does it alone. Across the 794 presets the median is 306 partials within 40 dB at the stroke's top, as counted by the study's measure (section 10 of studies/dubstep-basses.md).
* The sub, going straight out, stays a sine: its 2nd and 3rd harmonics 49 and 51 dB under it, the little the ceiling adds.

## 5. Macros

The clock's rate is the line's rhythm, so it is the first macro: a map steps it between a quarter bar, a sixth (the quarter-bar triplet), and an eighth, by multiplying the clock's speed by 1, 1.5, or 2. The second, grit, drives the tube shaper up to 15 dB harder; the third, spread, raises the unison's wet by up to 0.4.

```calmsynth
insert map free --name rates
setting rates entries 3
setting rates lookup step
set rates "entry 1 in" 0
set rates "entry 1 out" 1
set rates "entry 2 in" 0.33
set rates "entry 2 out" 1.5
set rates "entry 3 in" 0.67
set rates "entry 3 out" 2
modulate rates out clock speed 1 2 --name "rate steps"
insert macro free --name rate
modulate rate value rates in 0 1
insert macro free --name grit
setting grit macro 2
modulate grit value drive drive 0 15
insert macro free --name spread
setting spread macro 3
modulate spread value width wet 0 0.4
save "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
```

## 6. The family

### 6.1. Gated Sub Bass Triplet

The clock half as fast again: strokes a sixth of a bar long, three to a half bar.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
set clock speed 1.5
save "patches/dubstep essentials/Gated Sub Bass Triplet CL.calmsynth"
```

### 6.2. Gated Sub Bass Driven

The sub through the tube shaper with the layer: its gain's connection to the ceiling, connection 26 as the patch loads (`show` lists them), is taken away and the gain connected into the shaper instead, as in 244 of the presets, where the sub goes through the rack: its sine gains odd harmonics, the 3rd 7 dB under it, the 5th 10, the 7th 13, where the direct sub's are 50 dB under, and it is no longer a separate clean layer but part of the growl. Use it where the low end should snarl with the rest; it is less clean on a large system and more audible on a small one.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
disconnect 26
connect "sub level" audio drive audio
set "sub level" dB -9
set output dB -2.3
save "patches/dubstep essentials/Gated Sub Bass Driven CL.calmsynth"
```

### 6.3. Sub Trade Bass

The sub and the layer take turns: the sub's gate is the opening turned over, open while the layer is shut, and the clock is redrawn so that the layer has the first half of each stroke and the sub the second, an eighth of a bar each at 120 BPM. The bottom and the top alternate within every stroke. This is the family the study calls the levels trading (7 percent of the presets), the riddim's skeleton reduced to its essence.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
set "sub gate" minimum 1
set "sub gate" maximum 0
set clock "point 2 length" 0.17
set clock "point 3 start" 0.5
set clock "point 3 length" 0.05
set clock "point 4 length" 0.25
set output dB 0
set trim dB -6
save "patches/dubstep essentials/Sub Trade Bass CL.calmsynth"
```
