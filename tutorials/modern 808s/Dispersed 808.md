# Dispersed 808

A disperser is a chain of allpass filters: it passes every frequency at the same level and changes only when each arrives. On a held note that changes no harmonic's level, only how the harmonics line up, so the wave's shape and its peak change while its spectrum does not. On the front of a note it pulls the frequencies apart in time, so that what was one thump becomes a chirp. This tutorial puts a disperser after the tube shaper of Tube 808 and measures both.

## 1. The disperser

32 stages at 200 Hz, Q 1, after the saturation and before the output. Each stage delays frequencies near 200 Hz by about 0.64 Q / f, 3.2 ms, and the bass below it by about 2 / (2 pi f Q), 1.6 ms; the top, far above, hardly at all. Over 32 stages the body of the note, the fundamental and the low harmonics, comes about 60 to 80 ms after the top.

```calmsynth
load "patches/modern 808s/Tube 808 CL.calmsynth"
insert disperser before output audio
setting disperser1 stages 32
set disperser1 frequency 200
```

## 2. What it does

Measured by the time each band of a held F1 takes to reach half its held level: without the disperser the 3rd and 5th harmonics are there at once and the fundamental at 71 ms, when the pitch drop has brought the note down into its band; with it, the 5th harmonic arrives at 71 ms, the 3rd at 79, the fundamental at 132, and everything above 1 kHz still at once. So the front of each note is its upper harmonics and the tail of its pitch drop first, the body after: a whip, a falling zap ahead of the thump.

On the held note the harmonics' levels are as they were, the 3rd 16 dB under the fundamental and the 5th 25, and so is the loudness. But the tube had lined the harmonics up into a wave with flattened tops, a crest of 1.7 dB; dispersed, the same harmonics no longer line up, and the crest is 3.6 dB. At the same loudness the peak is 7 dB higher, -4.8 dBTP where Tube 808 was at -11.7. The disperser costs headroom; section 4.2 puts that to use.

## 3. The smear macro

The release macro, which a held 808 line barely uses, gives way to smear: it brings the disperser's frequency down from 200 Hz to 100, which doubles the delay of the bass, so the body lands later behind the zap.

```calmsynth
remove release
insert macro free
rename "free macro1" smear
setting smear macro 3
modulate smear value disperser1 frequency 1 0.5
save "patches/modern 808s/Dispersed 808 CL.calmsynth"
```

## 4. The family

### 4.1. Dispersed Zap 808

64 stages: the body now comes 140 to 190 ms after the top, so each note begins with an audible downward zap before the bass lands. The peak is 1.5 dB higher still, so the output comes down to match.

```calmsynth
load "patches/modern 808s/Dispersed 808 CL.calmsynth"
setting disperser1 stages 64
set output dB -12
save "patches/modern 808s/Dispersed Zap 808 CL.calmsynth"
```

### 4.2. Dispersed Clip 808

A soft clipper after the disperser, driven 9 dB. Without the disperser the same clipper would take the tube's flattened wave nearly to a square, the 3rd harmonic 11 dB under the fundamental, the 5th 17, the 7th 22. Dispersed, the wave it is fed has narrower, taller peaks, and clipping those makes fewer upper harmonics: the 3rd 13 dB under, the 5th 23, the 7th 34. The note is clipped as hard, its crest 1.3 dB, but rounder and darker than a plain double clip. Dispersion before a clipper is a tone control of its own, not an effect after the sound. The zap of the front is kept.

```calmsynth
load "patches/modern 808s/Dispersed 808 CL.calmsynth"
insert "soft clipper" before output audio
rename distortion1 clip
set clip drive 9
set output dB -14
save "patches/modern 808s/Dispersed Clip 808 CL.calmsynth"
```

### 4.3. Dispersed Air 808

64 stages at 1 kHz: the delay is in the upper harmonics now, about 40 ms at 1 kHz, and the body is barely moved. The front is a thump with a short metallic chirp in its top, and the crest rises only to 2.0 dB.

```calmsynth
load "patches/modern 808s/Dispersed 808 CL.calmsynth"
setting disperser1 stages 64
set disperser1 frequency 1000
save "patches/modern 808s/Dispersed Air 808 CL.calmsynth"
```
