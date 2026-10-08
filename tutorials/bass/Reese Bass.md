# Reese Bass

The reese is the bass of drum and bass, named after Kevin Saunderson's "Just Want Another Chance", released as Reese: two sawtooth waves a few cents apart, so close in pitch that they drift in and out of phase, cancelling and reinforcing each other's harmonics in a slow, rolling sweep. Nothing modulates a filter to make that sweep; it is the beating of the two saws, each harmonic beating n times as fast as the fundamental. Here the two saws are two unison copies of a wavetable oscillator, a slow LFO moves how far apart they are so the roll speeds up and slows down, and a sine underneath keeps the fundamental steady while the saws' own fundamentals cancel.

## 1. Two saws

Replace the starting saw with a wavetable oscillator and write a saw into its one frame by formula: every harmonic at 2 over pi h, which is a saw of full scale. Two unison copies with a detune of 0.12 semitones sit 0.12 either side of the note, 24 cents apart: at C2 they beat about once a second. A spread of 0.5 puts them half apart in the stereo field, wide but not so wide that a mono club system loses them.

```calmsynth
new "Reese Bass.calmsynth"
replace VA1 wavetable
table harmonics WT1 "2 / (pi * h)" --phase 0
table rename WT1 saw
setting WT1 unison 2
set WT1 detune 0.12
set WT1 spread 0.5
```

## 2. The envelope and the filter

An envelope on the voice sum's amplitude, multiplying it from 0 to 1, opens each note and a short release closes it. A ladder low pass at 900 Hz takes off the fizz above the reese's body, and 6 dB of drive into it thickens the saws as an analog mixer driven hard does.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" release 0.08
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 900
set filter drive 6
```

## 3. The sub

Two saws that beat cancel their fundamentals once every beat: `movement` of a held C2 with only the saws reads the sub band, 20 to 60 Hz, moving 22 dB at 1 Hz, the beating's rate. A bass that loses its bottom once a second does not hold a dance floor up. A gain before the voice sum gives the saws a level of their own, and a sine beside it goes straight to the voice sum as a steady sub.

```calmsynth
insert gain before "voice sum" audio
rename gain1 "reese level"
insert sine beside "reese level"
rename VA1 sub
```

## 4. The drift

A reese at one detune rolls at one speed. A sine LFO inserted free, global so it carries on from note to note, synced at 0.125 Hz, one cycle every four bars, moves the detune from 0.06 to 0.24 semitones: the roll slows almost to a stop and then quickens to four or five beats a second across a phrase.

```calmsynth
insert sine free
rename "free VA1" drift
setting drift "tempo sync" on
set drift frequency 0.125
modulate drift audio WT1 detune -0.06 0.12
```

`render --tap "WT1 detune"` over 8 seconds reads it moving from 0.06 to 0.24, lowest at 6 seconds and highest at 2.

## 5. Playing it as a bass

One note at a time, each starting afresh.

```calmsynth
mono retrigger
set "voice sum" dB -2.3
```

## 6. Macros

Three macros: the filter's cutoff (cutoff, up to 3000 Hz more, from a dark roll to a buzzing one), how far apart the saws are (detune, up to 0.3 semitones more, from a slow roll to a sour chorus), and how hard the ladder is driven (drive, up to 18 dB more).

```calmsynth
insert macro free
rename "free macro1" cutoff
modulate cutoff value filter cutoff 0 3000
insert macro free
rename "free macro1" detune
setting detune macro 2
modulate detune value WT1 detune 0 0.3
insert macro free
rename "free macro1" drive
setting drive macro 3
modulate drive value filter drive 0 18
save "patches/bass/Reese Bass CL.calmsynth"
```

## 7. The family

Each of these starts from Reese Bass and changes one thing or a few.

### 7.1. Reese Dark

The filter at 350 Hz, so only the first few harmonics roll: the low, menacing reese under a liquid drum and bass tune.

```calmsynth
load "patches/bass/Reese Bass CL.calmsynth"
set filter cutoff 350
set "voice sum" dB -2
save "patches/bass/Reese Dark CL.calmsynth"
```

### 7.2. Reese Wide

Four copies, spaced across the stereo field from left to right, 0.2 semitones apart at the outside: each harmonic now beats against three others at different rates, so the roll is a shimmer rather than a sweep.

```calmsynth
load "patches/bass/Reese Bass CL.calmsynth"
setting WT1 unison 4
setting WT1 "spread mode" spaced
set WT1 spread 1
set WT1 detune 0.2
set "voice sum" dB -3.5
save "patches/bass/Reese Wide CL.calmsynth"
```

### 7.3. Reese Neuro

The neurofunk reese: a wavefolder before the filter folds the saws' peaks back down, adding bright, shifting harmonics, and a comb filter after it, tuned by the key and fed back briefly, rings at its pitch and every harmonic of it. A triangle LFO, synced at a crotchet, sweeps the comb's pitch from an octave above the note to a ninth above that and back, so a metallic resonance runs up and down each note. With the filter opened to 2500 Hz the fold and the comb are heard.

```calmsynth
load "patches/bass/Reese Bass CL.calmsynth"
insert wavefolder before filter audio
rename distortion1 fold
set fold drive 6
insert comb before "reese level" audio
rename comb1 comb
set comb decay 0.08
insert triangle free
rename "free VA1" sweep
voicing sweep per-voice
setting sweep retrigger "every note"
setting sweep "edge smoothing" none
setting sweep "tempo sync" on
set sweep frequency 2
modulate sweep audio comb pitch 12 31
set filter cutoff 2500
set "voice sum" dB -1
save "patches/bass/Reese Neuro CL.calmsynth"
```
