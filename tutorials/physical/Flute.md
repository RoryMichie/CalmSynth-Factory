# Flute

A flute has no reed. The player blows a jet of air across the edge of the embouchure hole, and the jet flips from one side of the edge to the other as the air in the bore pushes it; the bore is open at both ends, so it resonates at every harmonic of its note, and the jet, being slow to bend, lets the bore's own resonances ring above the note. The instrument kit's flute preset is that loop: a jet on a bore open at the mouth, with the bore tuned to the jet so that the jet's travel sets the tone rather than the pitch. This tutorial plays it with a level, a room, a gentle vibrato that is always there, and macros for breath and vibrato. Its idea is the jet: the pan flute in its family is the same loop with the jet set differently.

## 1. The kit

Remove the starting oscillator, WT1, and put the flute before the voice sum's audio input. The jet blows while the key is held and stops when it is let go. Its travel is half the note's period, its rest is a fifth of the way off the edge, so it spends longer on one side and makes the even harmonics a concert flute has, and its low pass is at the note itself, so it bends slowly.

```calmsynth
new "Flute.calmsynth"
remove WT1
insert flute before "voice sum" audio
rename "instrument kit1" flute
```

Measured at C5, the second harmonic is 15 dB under the first and the third 12 dB under, and the upper harmonics fall away steadily: a full, round tone that speaks within about 50 ms in the middle of the range and is within 4 cents of the note from C4 to C6.

## 2. Level and room

As with every kit, the level is a gain after the voice sum. A blown note has a low crest, so 6 dB brings the phrase to about -16 LUFS short-term with its true peak near -10 dBTP.

```calmsynth
insert gain before master audio
rename gain1 level
set level dB 6
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 1.8
set room "pre-delay" 0.02
```

## 3. Vibrato

A flautist's vibrato is part of the tone. A sine LFO at 5 Hz moves the kit's pitch 0.08 semitones either side, 15 cents from top to bottom, and the modulation is renamed so a macro can widen it.

```calmsynth
insert sine free
rename "free VA1" vibrato
set vibrato frequency 5
modulate vibrato audio flute pitch -0.08 0.08
rename mod1 "vibrato depth"
```

## 4. Macros

Breath adds up to 0.3 to the jet's turbulence, an airier flute. Vibrato amount widens the vibrato by 0.2 semitones either way, to 51 cents from top to bottom. Space opens the room, more gently than on a struck instrument, since a reverb fed a held note builds up: up to 0.2 more mix and 1.5 seconds more decay.

```calmsynth
insert macro free
rename "free macro1" breath
modulate breath value flute noise 0 0.3
insert macro free
rename "free macro1" "vibrato amount"
setting "vibrato amount" macro 2
modulate "vibrato amount" value "vibrato depth" minimum 0 -0.2
modulate "vibrato amount" value "vibrato depth" maximum 0 0.2
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.2
modulate space value room decay 0 1.5
save "patches/physical/Flute CL.calmsynth"
```

## 5. The family

### 5.1. Pan Flute

A jet resting right on the edge, with travel half the period, feeds every odd harmonic and starves the even ones. The pan flute preset's jet offset of 0.1 and a jet cutoff of 16 times the note, which lets the jet follow the bore quickly, give it: at C4 the third, fifth, and seventh harmonics 5 to 11 dB under the first and the even ones 34 to 37 dB under, hollow and near a square.

```calmsynth
load "patches/physical/Flute CL.calmsynth"
set flute "jet offset" 0.1
set flute "jet cutoff" 16
set level dB 7
save "patches/physical/Pan Flute CL.calmsynth"
```

### 5.2. Piccolo

An octave up, as a piccolo sounds, and more than that: an octave alone is the flute played higher. The piccolo's narrow bore and small embouchure make it airier and shriller. More turbulence, 0.2, is the air. A jet cutoff of 1.5 times the note lets the jet follow the bore a little faster, which raises the odd harmonics: at C4, sounding C5, the third is 4 dB under the first where the flute's at C5 is 9, and the fifth 8 under where the flute's is 17, while the even ones stay near the flute's. The bell at 9000 Hz at both ends lets the top through, and the vibrato is quicker, at 6 Hz, as a piccolo player's tends to be. Measured against the flute played an octave higher, so that both sound the same notes, the two are 8 dB apart on average; against the pan flute an octave higher, 6.

```calmsynth
load "patches/physical/Flute CL.calmsynth"
set flute pitch 12
set flute noise 0.2
set flute "jet cutoff" 1.5
set flute "bass bell" 9000
set flute "treble bell" 9000
set vibrato frequency 6
save "patches/physical/Piccolo CL.calmsynth"
```

### 5.3. Soft Flute

A shorter jet, 0.35 of the period: the kit lengthens the bore to keep the note in tune, which puts the bore's upper resonances off the note's harmonics, so they sound less. At C5 the third harmonic falls from 12 to about 21 dB under the first and the fifth from 22 to 38: a softer, purer flute, near the point where the jet would jump to the octave.

```calmsynth
load "patches/physical/Flute CL.calmsynth"
set flute jet 0.35
save "patches/physical/Soft Flute CL.calmsynth"
```
