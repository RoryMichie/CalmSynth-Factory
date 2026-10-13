# Odd Formant Growl

Two thirds of the dubstep presets measured move a wavetable's position with an LFO, and in 10 percent the frame sweep is the part that makes most of the movement (studies/dubstep-basses.md, sections 5.3 and 6). Measured frame by frame, the swept tables have two things in common. Each frame has a formant, a band standing a median 18 dB above the spectrum's slope, and across the table that band travels a median 3.2 octaves, smoothly, neighbouring frames 4 dB apart where frames drawn at random are 10. And the tables split in two: 42 percent keep nearly all their power on the odd harmonics, as a square does, and most of the rest have every harmonic, as a saw does.

The tables in those presets are recordings resampled from other synthesizers, and are not ours to ship. This tutorial writes one by formula that has what was measured: odd harmonics only, two formants moving together over 32 frames. Then the clock sweeps it.

## 1. The table

The layer's saw is replaced by 32 frames written from one formula of the harmonic h and the frame's place z, from 0 at the first frame to 1 at the last:

* `if(h % 2 == 1, 1, 0) / h` is a square: odd harmonics only, each at one over its number.
* `exp(-((log2(h) - c) ^ 2) / 0.18)` is a bump on the harmonics, centred c octaves above the fundamental, about two thirds of an octave wide where it is half its height: a formant.
* The first formant's centre runs from 3 octaves above the fundamental (the 8th harmonic) at z of 0 to 7 octaves (the 128th) at z of 1, raised 16 times (24 dB, past the hardest quarter of the presets' tables, whose formants stand a median 18 dB and a quarter of them 25 dB or more above the slope); a second, half its height, runs from 4.3 to 7.8 octaves. Four octaves of travel is the presets' tables' upper quartile. The square multiplied by 1 plus both is the frame.

At the layer's pitch, the note itself, F1 for an F1 note, the first formant goes from 350 Hz to 5.6 kHz and the second from 860 Hz to 9.7 kHz.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
table harmonics layer "if(h % 2 == 1, 1, 0) / h * (1 + 16 * exp(-((log2(h) - (3 + 4 * z)) ^ 2) / 0.18) + 8 * exp(-((log2(h) - (4.3 + 3.5 * z)) ^ 2) / 0.18))" --frames 1-32
table rename layer "odd formants"
table normalize layer --each
setting layer interpolation "audio-rate crossfade"
```

`table show layer` reads every frame's odd share as 1 and its brightness, the mean harmonic by power, rising from 4.3 at frame 1 to 16.0 at frame 32.

## 2. The clock as a ramp

The clock is redrawn as a rising ramp: from nothing to full in 480 ms, then back to nothing in 20 ms. The opening shuts the note only for the first 48 ms of each stroke, where the ramp is under a tenth, so each stroke is a separate hit; and the ramp drives the table's frame from the first to the last. So every stroke is a vowel opening from a closed "oo" to a bright "ah", as the presets' frame sweeps do; the same ramp raises the layer's level and opens the skeleton's low pass from 200 Hz to 6.4 kHz, so the vowel, the filter, and the level all open together.

```calmsynth
setting clock points 2
set clock "point 1 start" 0
set clock "point 1 length" 0.48
set clock "point 2 start" 1
set clock "point 2 length" 0.02
modulate clock audio layer frame 0 1
set output dB -6.7
save "patches/dubstep essentials/Odd Formant Growl CL.calmsynth"
```

Measured on a held F1, the centroid travels 2.1 octaves a stroke (1.5 before the formants were raised to 24 dB and their travel to four octaves, and the low pass and level made to open with the ramp), and the layer has 351 partials within 40 dB of its loudest at the stroke's top, past the presets' median of 306. The compressor levels the formant's height, as it does in the presets: measured against the partials around it, the formant stands 15 dB proud at the stroke's top, the presets' median.

## 3. The family

### 3.1. Full Formant Growl

The same formants on every harmonic, as a saw has them: the other kind of table, brassier, with the octave above each odd harmonic filled in.

```calmsynth
load "patches/dubstep essentials/Odd Formant Growl CL.calmsynth"
table harmonics layer "1 / h * (1 + 16 * exp(-((log2(h) - (3 + 4 * z)) ^ 2) / 0.18) + 8 * exp(-((log2(h) - (4.3 + 3.5 * z)) ^ 2) / 0.18))" --frames 1-32
table rename layer "full formants"
table normalize layer --each
set output dB -5.1
save "patches/dubstep essentials/Full Formant Growl CL.calmsynth"
```

### 3.2. Odd Formant Growl Yoy

The ramp turned into a hump, up and back down within each stroke: the vowel opens and closes, "yoy", where the ramp only opened it.

```calmsynth
load "patches/dubstep essentials/Odd Formant Growl CL.calmsynth"
setting clock points 3
set clock "point 1 length" 0.25
set clock "point 2 length" 0.23
set clock "point 3 start" 0.05
set clock "point 3 length" 0.02
save "patches/dubstep essentials/Odd Formant Growl Yoy CL.calmsynth"
```
