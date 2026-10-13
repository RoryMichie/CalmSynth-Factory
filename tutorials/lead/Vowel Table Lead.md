# Vowel Table Lead

A vowel is a shape of spectrum: a few peaks, the formants, at frequencies fixed by the shape of the mouth, whatever note is sung. This tutorial writes the five vowels into a wavetable by formula, one frame each, and uses the wavetable oscillator's vocode warp to keep their formants where a mouth keeps them, in hertz, as the pitch moves. A slow LFO walks the frames from a to u and back, and the lead sings through every vowel in turn.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude multiplies it from 0 to 1. A quick attack and a sustain of 0.8 under a slightly louder start give a sung note's front, and a release of 0.2 seconds lets it end like a breath running out.

```calmsynth
new "Vowel Table Lead.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.02
set "amp env" sustain 0.8
set "amp env" release 0.2
```

## 2. A formant series by formula

Replace VA1 with a wavetable oscillator and name it voice. A frame is a list of harmonics, and the vocode warp below reads harmonic h of the table as the spectrum at h times 43.066 Hz (the 88200 / 2048 Hz of a table's bin), whatever note is played. So a formula of h * 43.066 is a formula of frequency, and a vowel is written as its formants.

Each formant is one resonance, a peak of height L at F hertz falling away on either side over a width of B hertz:

```text
resonance(f) = L / (1 + ((f - F) / B)^2)
```

the shape of a two-pole resonance's power. A vowel is the sum of its first three, with their frequencies and levels from the classic tenor tables the formant filter uses, and their widths doubled, so that a high note, whose harmonics are far apart, still finds each formant. Frame 1 is a, frame 2 e, frame 3 i, frame 4 o, frame 5 u; frames past the table's end are made as they are written.

```calmsynth
replace VA1 wavetable
rename WT1 voice
table harmonics voice "1 / (1 + ((h * 43.066 - 650) / 80) ^ 2) + 0.5 / (1 + ((h * 43.066 - 1080) / 90) ^ 2) + 0.45 / (1 + ((h * 43.066 - 2650) / 120) ^ 2)" --frames 1
table harmonics voice "1 / (1 + ((h * 43.066 - 400) / 70) ^ 2) + 0.2 / (1 + ((h * 43.066 - 1700) / 80) ^ 2) + 0.25 / (1 + ((h * 43.066 - 2600) / 100) ^ 2)" --frames 2
table harmonics voice "1 / (1 + ((h * 43.066 - 290) / 50) ^ 2) + 0.18 / (1 + ((h * 43.066 - 1870) / 90) ^ 2) + 0.13 / (1 + ((h * 43.066 - 2800) / 100) ^ 2)" --frames 3
table harmonics voice "1 / (1 + ((h * 43.066 - 400) / 50) ^ 2) + 0.32 / (1 + ((h * 43.066 - 800) / 80) ^ 2) + 0.25 / (1 + ((h * 43.066 - 2600) / 100) ^ 2)" --frames 4
table harmonics voice "1 / (1 + ((h * 43.066 - 350) / 50) ^ 2) + 0.1 / (1 + ((h * 43.066 - 600) / 60) ^ 2) + 0.14 / (1 + ((h * 43.066 - 2700) / 100) ^ 2)" --frames 5
table normalize voice --each
table rename voice "vowels"
```

Normalizing each frame to its own peak keeps the vowels near one loudness, as the a would otherwise stand 6 dB over the u.

## 3. The vocode warp

Played as it is, the table would put its formants at harmonic numbers, so they would rise with the note, a voice sped up. The vocode spectral warp reads the table at the note's own pitch instead: at its resting amount of 0.5, harmonic h of the note takes the table's value at h times the note's frequency, so the formants stay at 650, 1080 and 2650 Hz on every key. Below 0.5 it moves them down, above it up, an octave at either end. Choosing the mode puts the amount at 0.5; setting it says so in the patch.

```calmsynth
setting voice "spectral warp mode" vocode
set voice "spectral warp" 0.5
```

## 4. Walking the vowels

A triangle inserted free is an LFO for every voice. With tempo sync on, 0.25 Hz is one cycle every two bars, and it moves the frame from 0 to 1 and back: a, e, i, o, u, and back to a. The crossfade between frames, the oscillator's interpolation, moves each harmonic's level smoothly from one vowel to the next. The modulation is named walk depth, for the variations to change.

```calmsynth
insert triangle free
rename "free VA1" "vowel lfo"
setting "vowel lfo" "tempo sync" on
set "vowel lfo" frequency 0.25
modulate "vowel lfo" audio voice frame 0 1
rename mod2 "walk depth"
```

## 5. Singing it

A sine LFO at 5.5 Hz moving the pitch 0.15 semitones either way is a singer's vibrato. Mono with a glide of 60 ms slides between notes played legato, as a voice does. The note's velocity sets the level over 9 dB, and the voice sum's dB sets the patch's loudness.

```calmsynth
insert sine free
rename "free VA1" vibrato
set vibrato frequency 5.5
modulate vibrato audio voice pitch -0.15 0.15
rename mod2 "vibrato depth"
mono glide
glide time 0.06
modulate note velocity "voice sum" dB -9 0
set "voice sum" dB 1
```

## 6. Macros

Three macros: vowels, which speeds the walk from two bars a cycle to two beats; throat, which takes the spectral warp down a quarter, moving every formant down half an octave, a bigger singer; and vibrato, which deepens the vibrato to half a semitone.

```calmsynth
insert macro free
rename "free macro1" vowels
modulate vowels value "vowel lfo" frequency 0 0.75
insert macro free
rename "free macro1" throat
setting throat macro 2
modulate throat value voice "spectral warp" 0 -0.25
insert macro free
rename "free macro1" "vibrato amount"
setting "vibrato amount" macro 3
modulate "vibrato amount" value "vibrato depth" maximum 0 0.35
save "patches/lead/Vowel Table Lead CL.calmsynth"
```

## 7. The family

Each of these starts from Vowel Table Lead and changes one thing.

### 7.1. Vowel Table Bass

The same table under a bass line: no vibrato, retriggering, and the frame resting between i and o, with the LFO, now one cycle every two beats, taking it a fifth of the table further, past o, and back. The formants stay at their hertz while the line moves, so every note says the same vowel, which the same table read at harmonic numbers, without the warp, cannot give. A bass note has its fundamental far under the lowest formant, so the table leaves it out; a sine through a gain beside the voice, 10 dB down, puts it back, as in the talking bass.

```calmsynth
load "patches/lead/Vowel Table Lead CL.calmsynth"
remove vibrato
remove "vibrato amount"
mono retrigger
set voice frame 0.6
set "vowel lfo" frequency 1
set "walk depth" maximum 0.2
insert gain beside voice
rename gain1 "sub level"
insert sine before "sub level" audio
rename VA1 sub
set "sub level" dB -10
set "voice sum" dB 6
save "patches/bass/Vowel Table Bass CL.calmsynth"
```

### 7.2. Vowel Table Pad

Five unison copies a fifth of a semitone apart, poly, a slow attack and a long release, and the vowels walking every eight bars: a pad that slowly says "aah, eh, ee, oh, ooh".

```calmsynth
load "patches/lead/Vowel Table Lead CL.calmsynth"
setting voice unison 5
voices 16
set "amp env" attack 0.8
set "amp env" sustain 1
set "amp env" release 1.5
set "vowel lfo" frequency 0.0625
set "voice sum" dB -6
save "patches/pad/Vowel Table Pad CL.calmsynth"
```

### 7.3. Vowel Table Scat

A sample and hold in place of the walk: on every eighth note it draws a new frame anywhere in the table, so the lead jumps from vowel to vowel, "ba-dee-oh-ah", a scat singer's syllables on every note held. The vowels macro went with the LFO it moved, so a new first macro, chatter, speeds the syllables to sixteenths.

```calmsynth
load "patches/lead/Vowel Table Lead CL.calmsynth"
remove "vowel lfo"
remove vowels
insert "sample and hold" free
rename "free S&H1" syllables
setting syllables "tempo sync" on
set syllables frequency 4
modulate syllables audio voice frame 0 1
insert macro free
rename "free macro1" chatter
modulate chatter value syllables frequency 0 4
save "patches/lead/Vowel Table Scat CL.calmsynth"
```
