# Tube 808

A pure sine at 40 Hz is felt more than heard, and on a phone or a laptop it is not heard at all. Most modern 808s are therefore saturated: a shaper bends the sine's peaks, which adds harmonics at whole multiples of the note, and those harmonics, at 130, 220, 300 Hz and up for an F1, are what a small speaker plays. The ear hears the missing fundamental from them, and the note keeps its pitch. This tutorial adds a tube shaper to Sine 808 and measures what it adds and what it keeps on a small speaker.

## 1. The tube shaper

The tube shaper is Serum's Tube distortion, the commonest in the 808 presets measured (22 of 61 that distort). It is symmetric: it bends the positive and negative peaks alike, so it makes odd harmonics only, the 3rd, 5th, 7th, and on. It goes after the voice sum, where the voices are summed and the amplitude envelope has been applied, so that a note fading out is shaped less as it fades. Its amount, its own drive inside the curve, is 0.9, and its drive in dB is 0, as the voice sum already brings the sine to the level the curve was set for.

```calmsynth
load "patches/modern 808s/Sine 808 CL.calmsynth"
insert "tube shaper" before master audio
rename distortion1 saturation
set saturation amount 0.9
set saturation drive 0
```

Measured on a held F1: the 3rd harmonic 16 dB under the fundamental, the 5th 25 dB under, the 7th 32, the 9th 37, and every even harmonic more than 120 dB under, nothing. These are the saturated presets' median levels within a few dB (15, 29, 39). The wave's crest factor, its peak over its RMS, falls from a sine's 3.0 dB to 1.7: the peaks are rounded off towards a square, so the note is louder for its peak.

## 2. On a small speaker

Through a high pass at 100 Hz, 24 dB an octave, the sine of Sine 808 loses 21 LU; this patch loses 11. That is the whole reason the shaper is there: on a full-range system the patch sounds much as the sine does, a little thicker; on a phone the sine is gone and this is still a bass line.

A gain after the shaper brings the patch to the library's loudness.

```calmsynth
insert gain before master audio
rename gain1 output
set output dB -10.5
```

## 3. The grit macro

A fourth macro pushes the shaper 12 dB harder and takes 4 dB off the output as it goes, so turning it changes the sound more than its level. At the top the 3rd harmonic is 12 dB under the fundamental, the 5th 18, and the 7th 23.

```calmsynth
insert macro free
rename "free macro1" grit
setting grit macro 4
modulate grit value saturation drive 0 12
modulate grit value output dB 0 -4 --name "grit trim"
save "patches/modern 808s/Tube 808 CL.calmsynth"
```

## 4. The family

Each changes the shape, and the output so that it plays at the same loudness.

### 4.1. Square 808

The hard clipper, driven 20 dB, cuts the sine's peaks flat: the wave is nearly a square, its crest 0.8 dB. The 3rd harmonic is 11 dB under the fundamental, the 5th 20; through the 100 Hz high pass it loses only 7.6 LU. The hardest, flattest of the family. Already clipped flat, it gets louder only a little as the grit macro drives it, so the macro takes off only 1 dB.

```calmsynth
load "patches/modern 808s/Tube 808 CL.calmsynth"
setting saturation shape hard
set saturation drive 20
set output dB -14
set "grit trim" maximum -1
save "patches/modern 808s/Square 808 CL.calmsynth"
```

### 4.2. Lopsided 808

The lopsided shaper is a tanh pushed off centre by its bias, so it bends one side of the wave more than the other, and that makes even harmonics too. With a bias of 0.4 and 18 dB of drive the 2nd harmonic, an octave up, is 17 dB under the fundamental, the 3rd 16, the 4th 25, the 5th 31: a full series falling evenly, warmer and more like a voice than the tube's odd one.

```calmsynth
load "patches/modern 808s/Tube 808 CL.calmsynth"
setting saturation shape lopsided
set saturation drive 18
set saturation bias 0.4
set output dB -12.8
save "patches/modern 808s/Lopsided 808 CL.calmsynth"
```

### 4.3. Diode 808

Serum's Diode, the third commonest shape in the presets, at half its amount: odd harmonics again, but the upper ones stronger than the tube's (the 5th 18 dB under, the 7th 22, the 9th 26), so the note has more buzz above its body and loses only 7 LU through the high pass. The grit macro takes off 1.5 dB as it drives.

```calmsynth
load "patches/modern 808s/Tube 808 CL.calmsynth"
setting saturation shape diode
set saturation amount 0.5
set output dB -12.9
set "grit trim" maximum -1.5
save "patches/modern 808s/Diode 808 CL.calmsynth"
```

### 4.4. Tube 808 Slow Slide

Sine 808 Slow Slide's glide on Tube 808: 300 ms with a halfway of 0.25. The harmonics move with the fundamental, the 3rd three times as far in hertz, so the hang and the rush are plainer to hear than on the sine.

```calmsynth
load "patches/modern 808s/Tube 808 CL.calmsynth"
glide time 0.3
glide halfway 0.25
save "patches/modern 808s/Tube 808 Slow Slide CL.calmsynth"
```
