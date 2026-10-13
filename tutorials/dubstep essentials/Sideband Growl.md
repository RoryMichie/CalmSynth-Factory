# Sideband Growl

FM is the commonest warp in the dubstep presets measured: on in half of them, with the modulator silent and two or three octaves above the carrier (studies/dubstep-basses.md, section 3.2). One of them fills to a roar at every stroke and, at the top of each, sounds a tone a minor second above the note, four octaves up. Measured, that tone is the 17th harmonic of its carrier, as loud as the fundamental, while the 16th, the note's own fourth octave, is 30 dB under it (studies/dubstep-basses.md, section 5.9). It is not a detuned copy, a comb, or the distortion: it is there with every effect off. It is a sideband, and this tutorial builds it from two sines.

## 1. Where the sidebands fall

Phase modulation of a sine carrier at frequency f by a sine modulator at r times f, with an index of b radians, gives partials at f, f plus and minus r f, f plus and minus 2 r f, and so on: the k-th pair at 1 + k r and k r - 1 times f, each as loud as the Bessel function J_k(b). With r a whole number every partial is a harmonic of f, so the sound stays in tune. But not every harmonic is there:

```text
partials at:   1,  r - 1,  r + 1,  2r - 1,  2r + 1,  3r - 1,  3r + 1, ...
levels:       J0      J1      J1      J2       J2       J3       J3
missing:            r,       2r,      3r, ...   (and every other one)
```

With r = 8, three octaves, the partials are the 1st, 7th and 9th, 15th and 17th, 23rd and 25th: pairs straddling the 8th, the 16th, and the 24th harmonics, which are not there at all. The 16th harmonic is the carrier's pitch four octaves up, and the 17th is 17/16 of it, 105 cents: a minor second above the note. The 15th is 16/15 below it, 112 cents, the minor second beneath. So the sound holds a pair of tones a semitone either side of the note's fourth octave, with the octave itself silent, and the ear, which hears the octave as the note, hears a semitone against it.

How loud each pair is depends on the index. Measured on two sines, three octaves apart, at the carrier's harmonics:

| Depth (cycles) | Index (radians) | 1st | 7th, 9th | 15th, 17th | 23rd, 25th |
|---|---|---|---|---|---|
| 0.1 | 0.63 | 0 | -9 | -25 | -44 |
| 0.26 | 1.63 | -3 | 0 | -7 | -18 |
| 0.4 | 2.51 | -20 | 0 | -2 | -7 |
| 0.6 | 3.77 | -1 | -24 | -1 | 0 |

dB from the loudest. At 0.6 cycles the 7th and 9th have nearly vanished, as J1 crosses nothing at an index of 3.83, and the 15th and 17th stand at full level beside the 1st: the semitone pair is at its strongest exactly where the index is highest, at the top of each stroke.

## 2. The carrier and the modulator

The layer becomes a sine, the carrier, its low pass passed by so that sidebands four octaves up are heard. A second wavetable oscillator for each voice, three octaves above the layer, is the modulator. Its copies go into the layer's copy FM, which moves the layer's phase by the modulator's wave times the depth in cycles; the depth rests at nothing.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
bypass tone
table harmonics layer "if(h == 1, 1, 0)"
table rename layer sine
insert wavetable free --name modulator
voicing modulator per-voice
setting modulator "key tracking" 1
set modulator pitch 48
connect modulator copies layer "copy FM"
set layer "copy FM depth" 0
```

## 3. The index on the clock

The clock moves the depth from nothing to 0.6 cycles, an index of 3.8 radians. Its gate shape, kept from Gated Sub Bass, holds it at full for most of each stroke and lets it fall to 0.8 and then to nothing at the end: so each stroke opens at the semitone pair, roars as the index falls through the 7th and 9th harmonics' peak, and ends in the bare sine as it shuts. A fourth macro adds up to 0.3 cycles more, past the table, where the 31st and 33rd harmonics and beyond come in and the sound fills toward noise.

```calmsynth
modulate clock audio layer "copy FM depth" 0 0.6 --name index
insert macro free --name more
setting more macro 4
modulate more value layer "copy FM depth" 0 0.3
set output dB -3
save "patches/dubstep essentials/Sideband Growl CL.calmsynth"
```

Measured on the layer alone, with the sub muted and the width, shaper, and compressor passed by, in the first 100 ms of a stroke: the 15th and 17th harmonics within 1 dB of the loudest, the 23rd and 25th 3 to 4 dB under, the 7th and 9th 5 dB under, the 1st 9 dB under, and the 16th 73 dB under, which is to say not there. In the Serum preset this was found in, at the top of its LFO, the 17th was 1 dB under the loudest and the 16th 37 dB under.

## 4. What the shaper and the compressor do to it

Through the tube shaper and the compressor the pairs stay: at the top of each stroke the 15th and 17th are 4 to 8 dB under the loudest. The shaper also writes in what FM left out. Two partials of a pair, the (2r - 1)th and (2r + 1)th, differ by twice the carrier's frequency, and every pair's partials differ from each other by even multiples of it, so the shaper's intermodulation lands on the even harmonics, exactly the missing ones: the 2nd, 8th, 16th, and 24th rise from 60 dB under the loudest to 12 to 24 dB under as each stroke falls. So the semitone still stands above the note's fourth octave, now with the octave faintly under it, and the spaces between the pairs are packed: this is the packing the shaper does, in its plainest form.

## 5. The family

### 5.1. Semitone Growl

The modulator four octaves above the carrier, r = 16: the first pair of sidebands is now the 15th and 17th, at J1, which is largest at an index of 1.8, a depth of 0.29 cycles. So the semitone pair comes at a lower index and on its own, with the 1st beside it and nothing between, the cleanest form of the sound.

```calmsynth
load "patches/dubstep essentials/Sideband Growl CL.calmsynth"
set modulator pitch 60
set index maximum 0.29
save "patches/dubstep essentials/Semitone Growl CL.calmsynth"
```

### 5.2. Sideband Growl Saw

A saw as the carrier: each of its harmonics, the n-th, is moved n times as far by the same modulator, so the n-th gets its own sidebands at n times the index, and they overlap. At the top of each stroke the spectrum is dense to the top, the noise-like roar the FM presets measure (their harmonic share the lowest of any family, 0.17).

```calmsynth
load "patches/dubstep essentials/Sideband Growl CL.calmsynth"
table harmonics layer "1 / h"
table rename layer saw
set index maximum 0.3
save "patches/dubstep essentials/Sideband Growl Saw CL.calmsynth"
```

### 5.3. Sideband Growl Fifth

The modulator a twelfth above the carrier, r = 3: partials at the 1st, 2nd and 4th, 5th and 7th, 8th and 10th, every harmonic but the multiples of 3. The gaps fall at the fifths, and the sound is hollow and nasal rather than biting.

```calmsynth
load "patches/dubstep essentials/Sideband Growl CL.calmsynth"
set modulator pitch 31.02
set output dB -1.5
save "patches/dubstep essentials/Sideband Growl Fifth CL.calmsynth"
```
