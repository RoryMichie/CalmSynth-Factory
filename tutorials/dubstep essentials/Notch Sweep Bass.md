# Notch Sweep Bass

A notch takes a narrow band out of an otherwise full spectrum. Swept, the hole travels, and on a spectrogram it draws a dark line through the harmonics. In 7 percent of the dubstep presets measured (studies/dubstep-basses.md, section 5.6) a notch sweep is what makes most of the movement, a band pass, phaser, or comb sweep in another 6 percent. A notch takes little power, so the level hardly moves while the timbre does: the presets in this family move 9 dB in level, the least of any family that moves.

This tutorial takes Gated Sub Bass, opens its top, redraws its clock as a long fall, and sweeps a notch down through the bright layer at every stroke.

## 1. The clock as a fall

Four points: up from nothing in 20 ms, then a straight fall from full to 0.55 over 360 ms, down to nothing in 60 ms, and 60 ms of silence. The opening keeps each stroke a separate hit; the fall is what the notch will follow. The low pass is opened to 9 kHz, so the layer's saw is bright through the notch's whole travel.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
set tone cutoff 9000
set clock "point 1 length" 0.02
set clock "point 2 length" 0.36
set clock "point 3 start" 0.55
set clock "point 3 length" 0.06
set clock "point 4 length" 0.06
```

## 2. The notch

The state-variable filter's notch at Q 1.2, about an octave wide where it is 3 dB down. It goes after the tube shaper, not before it: a hole cut before the tube shaper is filled again by it, as the shaper writes new harmonics into the gap from the harmonics either side (measured: the notch's line is plain on a spectrogram with the shaper bypassed and gone with it on). After the shaper it is a hole the shaper cannot fill, and the compressor after it, working on whole bands, leaves it as it is. A function moves it 2.8 octaves, `1000 * 2 ^ (2.8 * x)`, from 1 kHz at x of 0 to 7 kHz at x of 1. The clock drives x so that its fall from full to 0.55 is all of x's travel: the modulation's minimum is where the clock is at nothing, -1.22, so that 0.55 is 0 and 1 is 1, and the function holds x below 0 at 0. So each stroke opens with the hole at 7 kHz and drops it to 1 kHz, as the presets' notch sweeps travel, about 2.6 octaves either side.

```calmsynth
insert notch before multiband audio --name hole
set hole cutoff 0
set hole Q 1.2
insert function free --name "hole path"
setting "hole path" formula "1000 * 2 ^ (2.8 * x)"
modulate clock audio "hole path" x -1.2222 1
modulate "hole path" out hole cutoff 1000 6964
set output dB 0
save "patches/dubstep essentials/Notch Sweep Bass CL.calmsynth"
```

On a spectrogram each stroke draws a dark line falling from 7 kHz to 1 kHz through the harmonics. `movement --notes F1:4` reads the level of the mids, 500 Hz to 2 kHz, moving at 2 Hz as the hole passes through them, and the centroid only 1.6 octaves, the presets' notch family's median: a notch moves the timbre without moving the balance much.

## 3. The family

### 3.1. Double Notch Bass

A second notch an octave above the first, by the same clock: two holes falling together, an octave apart.

```calmsynth
load "patches/dubstep essentials/Notch Sweep Bass CL.calmsynth"
insert notch before multiband audio --name "upper hole"
set "upper hole" cutoff 0
set "upper hole" Q 1.2
modulate "hole path" out "upper hole" cutoff 2000 13928
save "patches/dubstep essentials/Double Notch Bass CL.calmsynth"
```

### 3.2. Band Sweep Bass

The notch turned into a band pass: the same travel, now the only band heard. The level moves with the band's place, and what is left is a resonant region falling through the stroke, the band-pass family's sound.

```calmsynth
load "patches/dubstep essentials/Notch Sweep Bass CL.calmsynth"
setting hole response "band pass"
set hole Q 3
set output dB 2.2
save "patches/dubstep essentials/Band Sweep Bass CL.calmsynth"
```

### 3.3. Comb Sweep Bass

A feedback comb in place of the notch, in its flange form: its delay is a period of its frequency, so it lifts that frequency and every multiple of it and cuts between them, a row of evenly spaced peaks and notches. Its frequency loses the function's modulation when it replaces the notch, as the comb's input is a frequency, not a cutoff, so it is connected again. Swept from 1 kHz to 7 kHz, the whole row slides, which on a spectrogram is a set of parallel bands moving together.

```calmsynth
load "patches/dubstep essentials/Notch Sweep Bass CL.calmsynth"
replace hole "feedback comb"
setting hole form flange
set hole feedback 0.6
set hole frequency 0
modulate "hole path" out hole frequency 1000 6964
save "patches/dubstep essentials/Comb Sweep Bass CL.calmsynth"
```
