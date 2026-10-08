# Vowel Growl

A growl that says words: "oo", then "ah", then "ee", and back, drawn as a rhythm across a bar. The vowels are written into a wavetable by formula, each frame a saw shaped by two formants, the two resonances that most tell one vowel from another, moving from "oo" through "ah" to "ee" across the frames. An MSEG draws the rhythm: its points are the vowels and their timing, synced to the bar, and the same MSEG pushes the oscillator's sync warp a little at the top of each stroke, so the "ee" tears.

## 1. The vowel table

The first formant of "oo" is near 325 Hz and its second near 650; "ah" near 715 and 1100; "ee" near 260 and 2300. A table has no pitch, so the formants are written as harmonics of C2, 65 Hz: "oo" at the 5th and 10th, "ah" at the 11th and 17th, "ee" at the 4th and 35th. Over the first half of the frames, z from 0 to 0.5, both formants glide from "oo" to "ah"; over the second half, from "ah" to "ee". Each is a bell curve in octaves a quarter of an octave wide, the second 0.7 of the first's height, on a saw at a tenth of its level, so there is always a little buzz between them.

The phase formula 0 starts every harmonic as a sine; normalizing brings the loudest frame to a peak of 1.

```calmsynth
new "Vowel Growl.calmsynth"
replace VA1 wavetable
table harmonics WT1 "2 / (pi * h) * (0.1 + exp(0 - ((log2(h) - log2(if(z < 0.5, lerp(5, 11, 2 * z), lerp(11, 4, 2 * z - 1)))) / 0.25) ^ 2) + 0.7 * exp(0 - ((log2(h) - log2(if(z < 0.5, lerp(10, 17, 2 * z), lerp(17, 35, 2 * z - 1)))) / 0.25) ^ 2))" --phase 0 --frames 1-64
table normalize WT1
table rename WT1 "oo ah ee"
setting WT1 unison 3
set WT1 detune 0.1
setting WT1 "random phase" 1
```

`table show WT1 32 --harmonics 20 --hertz 65` reads frame 32, the "ah": after the fundamental, its loudest harmonics are at 715 Hz, with 650 and 780 beside it, and a second peak at 1105 Hz.

## 2. Envelope, sub, and the clipper

An envelope on the voice sum's amplitude, multiplying it from 0 to 1. A gain gives the growl a level of its own and a sine beside it is the sub. A soft clipper before the gain, driven 15 dB, flattens the vowels' peaks into a snarl.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" release 0.06
insert gain before "voice sum" audio
rename gain1 "growl level"
set "growl level" dB 3
insert sine beside "growl level"
rename VA1 sub
insert "soft clipper" before "growl level" audio
rename distortion1 drive
set drive drive 15
```

## 3. The MSEG: the words

An MSEG inserted free is an LFO; made per voice and restarting with each note, its range 0 to 1, synced to the tempo, it draws the frame. Five points, each a level and the time to the next, a second being a minim at any tempo: from "oo" (0) up to "ah" (0.5) in a crotchet, the first segment fast at its start so the "ah" comes at once; on to "ee" (1) in another crotchet; back to "ah" over a minim, down nearly to "oo" (0.15) over another, and home to 0 over a third, two seconds in all, a bar. It loops for as long as the key is held.

```calmsynth
insert mseg free
rename "free MSEG1" mouth
voicing mouth per-voice
setting mouth retrigger "every note"
setting mouth "tempo sync" on
setting mouth range "0 to 1"
setting mouth points 5
set mouth "point 1 start" 0
set mouth "point 1 length" 0.25
setting mouth "point 1 curve" "fast start"
set mouth "point 2 start" 0.5
set mouth "point 2 length" 0.25
set mouth "point 3 start" 1
set mouth "point 3 length" 0.5
set mouth "point 4 start" 0.5
set mouth "point 4 length" 0.5
set mouth "point 5 start" 0.15
set mouth "point 5 length" 0.5
modulate mouth audio WT1 frame 0 1
```

`render --tap "WT1 frame"` reads the frame at 0.5 at a quarter of a second, 1 at half a second, 0.5 at one, and 0 at two, and repeating every 2 seconds.

## 4. The tear

The wavetable oscillator's sync warp plays the wave faster than its phase goes and starts it again at each cycle, a hard sync inside the oscillator. Choosing it sets the warp's rest to 0.5, where the wave plays as it is. The MSEG adds up to 0.15 to it, so at the "ee" the wave runs 2.3 times as fast and restarts, which tears its top: the growl's rasp comes and goes with the vowel.

```calmsynth
setting WT1 "warp mode" sync
modulate mouth audio WT1 warp 0 0.15
rename mod3 tear
mono retrigger
set "voice sum" dB -6
```

## 5. Macros

Three macros: speed (the MSEG's speed multiplied by up to 2, so the bar's words come in half a bar), tear (the sync warp's reach up 0.25 more, to about nine times as fast at the "ee"), and snarl (the clipper's drive up 12 dB with the growl down 4 dB to hold the level).

```calmsynth
insert macro free
rename "free macro1" speed
modulate speed value mouth speed 1 2
insert macro free
rename "free macro1" "tear depth"
setting "tear depth" macro 2
modulate "tear depth" value tear maximum 0 0.25
insert macro free
rename "free macro1" snarl
setting snarl macro 3
modulate snarl value drive drive 0 12
modulate snarl value "growl level" dB 0 -4
save "patches/bass/Vowel Growl CL.calmsynth"
```

## 6. The family

Each of these starts from Vowel Growl and changes one thing or a few.

### 6.1. Vowel Growl Half Time

The MSEG at half speed: the words take two bars, for a half-time drop.

```calmsynth
load "patches/bass/Vowel Growl CL.calmsynth"
set mouth speed 0.5
save "patches/bass/Vowel Growl Half Time CL.calmsynth"
```

### 6.2. Vowel Growl Clean

No tear and no clipping: the vowels as written, a bass that speaks rather than snarls. The macros still bring both back.

```calmsynth
load "patches/bass/Vowel Growl CL.calmsynth"
set tear maximum 0
set drive drive 0
set "growl level" dB 6
set "voice sum" dB -1
save "patches/bass/Vowel Growl Clean CL.calmsynth"
```

### 6.3. Vowel Growl Wide

Five copies, spaced across the stereo field, 0.3 semitones apart at the outside: a choir of growls saying the same words a little out of step with one another.

```calmsynth
load "patches/bass/Vowel Growl CL.calmsynth"
setting WT1 unison 5
setting WT1 "spread mode" spaced
set WT1 detune 0.3
save "patches/bass/Vowel Growl Wide CL.calmsynth"
```
