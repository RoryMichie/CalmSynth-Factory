# Dispersed 808

A disperser is a chain of allpass filters: every frequency passes at the same level, and what changes is when each arrives. Put after a hard-saturated 808 it changes no harmonic's level, only how the harmonics line up against one another. A clipped sine is a near-square, whose harmonics all line up at its two edges each cycle; dispersed, each band of harmonics arrives at a moment of its own within the cycle, so every cycle carries a small sweep instead of two clean edges. The note keeps its pitch and its spectrum, and takes on a strange, hollow, slightly vocoder-like texture that changes from note to note. This tutorial puts a disperser after Square 808 and measures it.

## 1. The disperser

16 stages at 1.5 kHz, Q 2, after the hard clipper and before the output. Each stage delays frequencies near 1.5 kHz by about 0.64 Q / f, so the 16 delay them by about 13.7 ms, over a band about f / Q wide, 750 Hz; the bass far below hardly at all.

```calmsynth
load "patches/modern 808s/Square 808 CL.calmsynth"
insert disperser before output audio
setting disperser1 stages 16
set disperser1 frequency 1500
set disperser1 Q 2
```

## 2. What it does to a saturated note

Measured on a held F1, against Square 808 without the disperser.

* **The spectrum is the same.** Every harmonic's level is within a fraction of a dB, the 3rd 11 dB under the fundamental and the 5th 20; the loudness is the same, and so is the loss through the 100 Hz high pass, 7.6 LU.
* **The phases are scattered.** Each harmonic's phase, measured against the fundamental's, moves by a different amount: the 2nd to the 16th by anything from 0 to 166 degrees, 74 degrees RMS over every harmonic within 50 dB of the loudest. Harmonics that once lined up into an edge now arrive spread out.
* **Each band arrives at its own moment in the cycle.** Folding a band's level by the phase of the note: in Square 808 every band from 300 Hz to 6 kHz is loudest at the same two points, the square's edges. Dispersed, 300 to 600 Hz is loudest 10.7 ms into each 22.9 ms cycle, 600 Hz to 1.2 kHz at 11.5 ms, 1.2 to 2.4 kHz at 5.7 ms, and 2.4 to 6 kHz at 17.2 ms. A spectrogram with windows shorter than a cycle shows it so: each cycle's energy smeared into a slanted tick across the bands where the square had a vertical edge.
* **The peaks change, the crest a little.** The flat-topped square becomes a wave with small spikes where bands happen to meet: the crest goes from 0.8 dB to 1.3, and the peak from -13.9 dBTP to -9.3 at the same loudness.
* **It changes with the note.** The delay is fixed in milliseconds, so it is a different share of the cycle at every key: at C2, whose cycle is 15.3 ms, the bands peak at 8.1, 11.0, 5.3, and 14.3 ms. The pattern of each cycle moves as the line moves, as a vocoder's bands would, which is what makes it sound alive rather than filtered.

## 3. The smear macro

The release macro, which a held 808 line barely uses, gives way to smear: it raises the disperser's Q from 2 to 6, narrowing the band it delays and lengthening the delay there threefold, to about 41 ms, nearly two cycles at F1.

```calmsynth
remove release
insert macro free
rename "free macro1" smear
setting smear macro 3
modulate smear value disperser1 Q 0 4
save "patches/modern 808s/Dispersed 808 CL.calmsynth"
```

## 4. The family

### 4.1. Dispersed Deep 808

64 stages: the delay at 1.5 kHz is about 55 ms, more than two cycles at F1, so the sweeps of one cycle run into the next ones. The 2.4 to 6 kHz band is loudest 21.5 ms into the cycle, at its very end; the texture is wetter and more smeared, the crest 1.7 dB.

```calmsynth
load "patches/modern 808s/Dispersed 808 CL.calmsynth"
setting disperser1 stages 64
save "patches/modern 808s/Dispersed Deep 808 CL.calmsynth"
```

### 4.2. Dispersed Low 808

8 stages at 400 Hz, Q 1: the scattering moves down into the body's harmonics, the 5th to the 10th. The body's own shape changes most, its peaks narrowing: the crest rises to 3.4 dB, and the upper band, 2.4 to 6 kHz, gathers at 5 ms into each cycle, 9 dB over its mean, a buzz with a different grain.

```calmsynth
load "patches/modern 808s/Dispersed 808 CL.calmsynth"
setting disperser1 stages 8
set disperser1 frequency 400
set disperser1 Q 1
save "patches/modern 808s/Dispersed Low 808 CL.calmsynth"
```

### 4.3. Dispersed Tube 808

The same treatment on the softer Tube 808, 16 stages at 600 Hz, Q 2, where its harmonics still have weight. The tube's flattened wave has all its bands loudest together, 6.4 ms into the cycle; dispersed, 300 to 600 Hz moves to 2.9 ms, 600 Hz to 1.2 kHz to 16.5, and 1.2 to 2.4 kHz to 18.6, 89 degrees RMS of phase moved, the crest 1.7 dB to 2.0. Gentler than the square's, as there is less above to scatter.

```calmsynth
load "patches/modern 808s/Tube 808 CL.calmsynth"
insert disperser before output audio
setting disperser1 stages 16
set disperser1 frequency 600
set disperser1 Q 2
save "patches/modern 808s/Dispersed Tube 808 CL.calmsynth"
```

### 4.4. Dispersed Zap 808

The other use, on the front of the note rather than its body: 64 stages at 200 Hz after Tube 808. The bass and the low harmonics are delayed 140 to 190 ms behind the top, so each note begins with a falling zap of its upper harmonics before the body lands. The held note's harmonics no longer line up into the tube's flattened wave: the crest rises from 1.7 dB to 3.8, so the output comes down 1.5 dB.

```calmsynth
load "patches/modern 808s/Tube 808 CL.calmsynth"
insert disperser before output audio
setting disperser1 stages 64
set disperser1 frequency 200
set output dB -12
save "patches/modern 808s/Dispersed Zap 808 CL.calmsynth"
```
