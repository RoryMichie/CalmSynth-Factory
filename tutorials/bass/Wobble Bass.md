# Wobble Bass

The wobble is the bass of 2010s dubstep: a bright bass note through a low-pass filter whose cutoff an LFO, locked to the tempo, swings open and shut, so the bass goes "wub" at a crotchet, a quaver, or a triplet, and the producer changes the rate bar by bar as the line's rhythm. Two ideas make this one: a function between the LFO and the cutoff, so the swing is even in octaves rather than in hertz, and a map that turns one macro into a choice of musical rates. A wavetable that grows from a sine into an FM buzz rides the same LFO, so the note brightens as the filter opens.

## 1. A table that grows

Replace the starting saw with a wavetable oscillator and write 32 frames by a wave formula: a sine whose phase is pushed by another sine at the same frequency, by 5 z radians. At frame 1, z is 0 and it is a pure sine; by frame 32 the push of 5 radians makes it a bright buzz with strong harmonics up to about the eighth, the sound of an FM operator with its index turned up. Three unison copies, 0.08 semitones apart at the outside, thicken it.

```calmsynth
new "Wobble Bass.calmsynth"
replace VA1 wavetable
table wave WT1 "sin(tau * x + 5 * z * sin(tau * x))" --frames 1-32
table rename WT1 "FM growing"
setting WT1 unison 3
set WT1 detune 0.08
```

## 2. Envelope, filter, and sub

An envelope on the voice sum's amplitude, multiplying it from 0 to 1. A ladder low pass at 24 dB an octave with a little resonance, Q 1.5, after the oscillator; its cutoff rests at 0 because the wobble will give it all of its value. A gain gives the wobble a level of its own, and a sine beside it is the sub, under the filter's reach, so the bottom stays when the filter shuts.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" release 0.08
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 0
set filter Q 1.5
insert gain before "voice sum" audio
rename gain1 "wobble level"
set "wobble level" dB 3
insert sine beside "wobble level"
rename VA1 sub
```

## 3. The wobble LFO, even in octaves

A sine LFO for each voice, starting afresh with each note, synced to the tempo. Its phase rests at 0.75, the bottom of the sine, so every note starts with the filter shut and opens: "wub", not "bwu". Its frequency rests at 0; the rate comes from the map in section 4.

The ear hears a cutoff's movement in octaves, not hertz: a sine swinging the cutoff from 78 to 5000 Hz in a straight line would spend half its swing above 2500 Hz, one octave, and rush through the other five. A function between does the bending: `5000 * 2 ^ (6 * (x - 1))` is 5000 Hz at x of 1 and six octaves lower, 78 Hz, at x of 0, an even octave for each sixth of the way. The LFO drives the function's x from 0 to 1, and the function's output adds to the cutoff by exactly its own range, 78.125 to 5000, so its numbers pass through unchanged. The same LFO moves the frame, so the table grows as the filter opens.

```calmsynth
insert sine free
rename "free VA1" wob
voicing wob per-voice
setting wob retrigger "every note"
setting wob "tempo sync" on
setting wob "edge smoothing" none
set wob frequency 0
set wob phase 0.75
insert function free
rename "free fn1" octaves
setting octaves formula "5000 * 2 ^ (6 * (x - 1))"
modulate wob audio octaves x 0 1
modulate octaves out filter cutoff 78.125 5000
rename mod3 "wobble depth"
modulate wob audio WT1 frame 0 1
```

## 4. Rates by a map

A map is a table of entries, each an input and an output. With its lookup on step, it gives the output of the highest entry at or below its input, so a smooth input becomes a few fixed values. Five entries turn 0 to 1 into the rates of a wobble, read at 120 BPM and synced to any tempo: 2 Hz a crotchet, 3 a crotchet triplet, 4 a quaver, 6 a quaver triplet, 8 a semiquaver. The map's output declares its range as 2 to 8, so modulating the LFO's frequency from 2 to 8 passes its numbers through. A macro into the map's input is then the rate: at 0 a crotchet, and each quarter of its travel the next rate.

```calmsynth
insert map free
rename "free map1" rates
setting rates entries 5
setting rates lookup step
set rates "entry 1 in" 0
set rates "entry 1 out" 2
set rates "entry 2 in" 0.25
set rates "entry 2 out" 3
set rates "entry 3 in" 0.5
set rates "entry 3 out" 4
set rates "entry 4 in" 0.75
set rates "entry 4 out" 6
set rates "entry 5 in" 1
set rates "entry 5 out" 8
modulate rates out wob frequency 2 8
rename mod4 "rate steps"
insert macro free
rename "free macro1" rate
modulate rate value rates in 0 1
```

`render --tap "wob frequency"` with the macro at 0, 0.3, 0.6, 0.9 and 1 reads 2, 3, 4, 6 and 8 Hz, steady through each note.

## 5. Playing it, and two more macros

One note at a time, each starting the wobble afresh. Two macros besides the rate: how far the filter shuts (floor, adding up to 0.6 to the function's x, which it holds at 1: the bottom of the swing rises evenly in octaves to about 950 Hz, and the top stays; the same macro raises the frame, so the bottom of each stroke is never a bare sine: the wobble never quite closes and the line comes forward), and how much it resonates (resonance, the Q up by 2.5, toward a squelch).

```calmsynth
mono retrigger
set "voice sum" dB -4.5
insert macro free
rename "free macro1" floor
setting floor macro 2
modulate floor value octaves x 0 0.6
modulate floor value WT1 frame 0 0.6
insert macro free
rename "free macro1" resonance
setting resonance macro 3
modulate resonance value filter Q 0 2.5
save "patches/bass/Wobble Bass CL.calmsynth"
```

`movement --notes C2:3` reads the low mids and the mids each moving more than 60 dB at 2.00 Hz.

## 6. The family

Each of these starts from Wobble Bass and changes one thing or a few.

### 6.1. Wobble Bass Fast

The map's rates doubled, a quaver at the rate macro's 0 and a demisemiquaver at its top, for the fast rolls at the end of a phrase. The map's output now declares 4 to 16, so the modulation into the LFO's frequency is given those ends too, to pass the numbers through unchanged.

```calmsynth
load "patches/bass/Wobble Bass CL.calmsynth"
set rates "entry 1 out" 4
set rates "entry 2 out" 6
set rates "entry 3 out" 8
set rates "entry 4 out" 12
set rates "entry 5 out" 16
set "rate steps" minimum 4
set "rate steps" maximum 16
save "patches/bass/Wobble Bass Fast CL.calmsynth"
```

### 6.2. Wobble Bass Gated

The LFO a square: the filter does not swing but jumps, shut for half of each cycle and wide open for the other half, a chopped "wub wub" with the sub steady under it.

```calmsynth
load "patches/bass/Wobble Bass CL.calmsynth"
setting wob shape square
set "voice sum" dB -2.5
save "patches/bass/Wobble Bass Gated CL.calmsynth"
```

### 6.3. Wobble Bass Yoy

The LFO a saw, rising: each cycle the filter opens steadily and snaps shut, and with the resonance higher the opening is heard as a vowel, "yoy".

```calmsynth
load "patches/bass/Wobble Bass CL.calmsynth"
setting wob shape saw
set wob phase 0
set filter Q 3
set "voice sum" dB -6.5
save "patches/bass/Wobble Bass Yoy CL.calmsynth"
```
