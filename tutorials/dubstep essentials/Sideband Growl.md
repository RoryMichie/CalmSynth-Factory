# Sideband Growl

FM is the commonest warp in the dubstep presets measured: on in half of them, with the modulator silent and two or three octaves above the carrier (studies/dubstep-basses.md, section 3.2). One of them, a quarter-bar FM growl, fills to a roar at every stroke and, at the top of each, sounds a tone near F#5, about 740 Hz. Played at F1, A1, C2, F2, and F3, its strongest partial between 500 Hz and 1.1 kHz stays between 720 and 870 Hz whatever the note (studies/dubstep-basses.md, section 5.9). So the tone is not a harmonic of the note. It is a resonance at a fixed frequency: the preset's voice filter, a high pass at Q 3.5 whose cutoff the LFO raises from 150 Hz to 870 Hz and holds between 750 and 810 Hz through the stroke. A resonant high pass lifts what lies at its cutoff about 11 dB, and takes away everything below it, so the resonance is the bottom edge of the sound and its loudest partial. Turn the filter off and the same band falls 10 to 15 dB, into the rest.

Two mechanisms make the sound, then: FM, which makes the dense material, and a resonant edge at a fixed frequency, which picks one place in it and stands it out. At F3 the two coincide, as the FM's 17th harmonic falls at 742 Hz, right on the resonance. This tutorial builds both.

## 1. Where the sidebands fall

Phase modulation of a sine carrier at frequency f by a sine modulator at r times f, with an index of b radians, gives partials at f, f plus and minus r f, f plus and minus 2 r f, and so on: the k-th pair at 1 + k r and k r - 1 times f, each as loud as the Bessel function J_k(b). With r a whole number every partial is a harmonic of f, so the sound stays in tune, but not every harmonic is there:

```text
partials at:   1,  r - 1,  r + 1,  2r - 1,  2r + 1,  3r - 1,  3r + 1, ...
levels:       J0      J1      J1      J2       J2       J3       J3
missing:            r,       2r,      3r, ...   (and every other one)
```

With r = 8, three octaves, the partials are the 1st, the 7th and 9th, the 15th and 17th, the 23rd and 25th: pairs straddling the 8th, 16th, and 24th harmonics, which are not there at all. How loud each pair is depends on the index. Measured on two sines three octaves apart, at the carrier's harmonics, in dB from the loudest:

| Depth (cycles) | Index (radians) | 1st | 7th, 9th | 15th, 17th | 23rd, 25th |
|---|---|---|---|---|---|
| 0.1 | 0.63 | 0 | -9 | -25 | -44 |
| 0.26 | 1.63 | -3 | 0 | -7 | -18 |
| 0.4 | 2.51 | -20 | 0 | -2 | -7 |
| 0.6 | 3.77 | -1 | -24 | -1 | 0 |
| 1.0 | 6.28 | | | | the 31st to 41st come in |

As the index rises the energy moves outward, pair by pair: the spread is about 2 (b + 1) r times f, Carson's rule. An index swept on every stroke is a bandwidth swept on every stroke.

## 2. The carrier and the modulator

The layer keeps its saw but drops two octaves under the note, as the preset's carrier does: an F1 note puts the carrier at 10.9 Hz, below hearing as a pitch, and its harmonics every 10.9 Hz all the way up, so that whatever the note there are partials within a few hertz of any fixed frequency for the edge (section 4) to pick out. Its low pass is passed by, so that sidebands far up are heard. A second wavetable oscillator for each voice, an octave above the note and so three octaves above the carrier, is the modulator, r = 8. Its copies go into the layer's copy FM, which moves the layer's phase by the modulator's wave times the depth in cycles; the depth rests at nothing. Each of the saw's harmonics, the n-th, is moved n times as far by the same modulator, so the n-th grows its own sidebands at n times the index and they overlap: the spectrum fills densely, the FM presets' noise-like roar (their harmonic share the lowest of any family, 0.17).

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
bypass tone
set layer pitch -24
insert wavetable free --name modulator
voicing modulator per-voice
setting modulator "key tracking" 1
set modulator pitch 12
connect modulator copies layer "copy FM"
set layer "copy FM depth" 0
```

## 3. The index on the clock

The clock moves the depth from nothing to 0.5 cycles, an index of 3.1 radians, near the FM presets' median top of 3.4. Its shape, kept from Gated Sub Bass, carries the depth from 0.5 down to 0.18 cycles through the body of each stroke and to nothing at the end, so each stroke opens with the energy spread out past the 17th and 25th harmonics and pulls it back in toward the 7th and 9th, and then the 1st, as it dies. A fourth macro adds up to half a cycle more, an index of 6.3, the FM presets' upper quartile: the energy then moves on to the 31st and 33rd and the sound fills toward noise, and the edge (section 4) is no longer the loudest thing in it. Measured on the sine carrier of section 1 at F1, at the stroke's body: at 0.5 cycles the 17th harmonic is the loudest, the 15th 3 dB under it; at 1.0 cycle the 31st is the loudest and the 17th 4 dB under it. On this patch's saw carrier the same depths spread energy over every partial, and the edge decides which stands out.

```calmsynth
modulate clock audio layer "copy FM depth" 0 0.5 --name index
insert macro free --name more
setting more macro 4
modulate more value layer "copy FM depth" 0 0.5
```

## 4. The resonant edge

The layer's low cut becomes the resonant high pass: Q 3.5, its cutoff given its whole travel by a function, `150 * 2 ^ (2.3 * min(1, x / 0.35))`, 150 Hz at x of 0 and 740 Hz from x of 0.35 up. The clock drives x, and the clock spends the body of each stroke between 1 and 0.35, so the edge rises to 740 Hz in the stroke's first 30 ms and holds there until the stroke falls: F#5, a semitone above the F5 that an F line's fourth octave sits on. Everything below the edge goes, and what lies at it stands about 11 dB above what lies around it. With the carrier two octaves under the note, its partials lie a quarter of the note's frequency apart, so there is always one at the edge; and at F3 the carrier's 17th harmonic is 742 Hz exactly, so the FM's sideband and the filter's resonance coincide there, as they do in the preset at F3.

```calmsynth
set "low cut" cutoff 0
set "low cut" Q 3.5
insert function free --name "edge path"
setting "edge path" formula "150 * 2 ^ (2.3 * min(1, x / 0.35))"
modulate clock audio "edge path" x 0 1
modulate "edge path" out "low cut" cutoff 150 739 --name "edge sweep"
set output dB -4.3
save "patches/dubstep essentials/Sideband Growl CL.calmsynth"
```

Played at F1, A1, C2, F2, and F3, the loudest partial between 300 Hz and 3 kHz is at 743, 719, 705, 743, and 742 Hz: the edge, in every key. Measured on a held F1, the centroid travels 3.1 octaves a stroke and the mids move 35 dB, both past the presets' upper quartile, and there are 379 partials within 40 dB of the loudest at the stroke's top.

## 5. What the shaper and the compressor do to it

The tube shaper writes in what FM left out. Every pair's partials differ from each other by even multiples of the carrier, so the shaper's intermodulation lands on the even harmonics, exactly the missing ones, which rise from 60 dB under the loudest to 12 to 24 dB under as each stroke falls; and the three-band compressor lifts all of it. The resonance survives both, as it is the loudest thing in the layer going in.

## 6. The family

### 6.1. Sideband Growl Keyed

The edge follows the note: with the filter's key tracking at 1 its cutoff is scaled by the note over 440 Hz, so the sweep's ends are multiplied by 440 over 43.65 to keep 740 Hz at F1. Now the edge sits on the 17th harmonic in every key, a semitone above the note's fourth octave, where the fixed edge sits on F#5 whatever is played, consonant against some notes and grinding against others. Fixed for a track in one key; keyed for a line that moves.

```calmsynth
load "patches/dubstep essentials/Sideband Growl CL.calmsynth"
setting "low cut" "key tracking" 1
set "edge sweep" minimum 1512
set "edge sweep" maximum 7449
save "patches/dubstep essentials/Sideband Growl Keyed CL.calmsynth"
```

### 6.2. Sideband Growl Sine

The carrier a sine at the note, the clean case of section 1: only the 1st, 7th and 9th, 15th and 17th, and so on are there, a carrier's width apart in pairs. At F1 the 17th harmonic, 742 Hz, falls on the edge and is the loudest partial between 300 Hz and 3 kHz; at C2 nothing lies near 740 Hz, and the loudest is the 9th, 589 Hz. Sparse FM gives the edge nothing to pick in most keys, which is why the presets' carriers are rich and low.

```calmsynth
load "patches/dubstep essentials/Sideband Growl CL.calmsynth"
table harmonics layer "if(h == 1, 1, 0)"
table rename layer sine
set layer pitch 0
set modulator pitch 36
save "patches/dubstep essentials/Sideband Growl Sine CL.calmsynth"
```

### 6.3. Sideband Growl Fifth

The modulator a twelfth above the carrier, r = 3: on a sine, partials at the 1st, 2nd and 4th, 5th and 7th, 8th and 10th, every harmonic but the multiples of 3; on the saw, every harmonic's sidebands land three harmonics away, a different weave. The sound is hollower and more nasal than the octave ratios', and the edge still stands out of it.

```calmsynth
load "patches/dubstep essentials/Sideband Growl CL.calmsynth"
set modulator pitch -4.98
set output dB -3.8
save "patches/dubstep essentials/Sideband Growl Fifth CL.calmsynth"
```

### 6.4. Sideband Growl Ringing

The edge at Q 7: it stands about 17 dB proud and rings at 740 Hz as each stroke opens, nearer a voice's "ah" held on one pitch.

```calmsynth
load "patches/dubstep essentials/Sideband Growl CL.calmsynth"
set "low cut" Q 7
save "patches/dubstep essentials/Sideband Growl Ringing CL.calmsynth"
```
