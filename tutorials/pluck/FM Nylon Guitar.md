# FM Nylon Guitar

A plucked string starts with every harmonic the pick gives it and loses its upper harmonics faster than its fundamental, so a note goes from bright to round as it fades. In FM, brightness is the modulator's index: how many sidebands the carrier is spread into. Give the index an envelope that falls faster than the carrier's level, and the note darkens as it dies, which is the whole of a plucked string to the ear. The DX7's guitars, harps, and clavinets are this idea, with the ratios and times changed. Here it is built in CalmSynth from the starting patch.

## 1. Three operators

Replace the starting oscillator, WT1, with the classic FM kit and give it three operators. Operator 1 is the carrier, the string's level. Operator 2, at the note's own frequency, modulates it: a 1:1 ratio puts the sidebands on every harmonic, so the tone stays a harmonic series however bright it gets. Operator 3, at three times the note, will be the pick. Every index rests at 0 so that envelopes can add to them, except operator 2's, which rests at 0.7 so that the note never quite becomes a sine; and operator 2 is fed back on itself a little, 0.5 radians, which bends its sine toward a saw and fills in the upper harmonics.

```calmsynth
new "FM Nylon Guitar.calmsynth"
replace WT1 "classic fm"
rename FM1 guitar
setting guitar operators 3
setting guitar "operator 3 destination" "operator 1"
set guitar "operator 1 index" 0
set guitar "operator 2 index" 0.7
set guitar "operator 2 feedback" 0.5
set guitar "operator 3 index" 0
set guitar "operator 3 ratio" 3
```

Operator 3's destination is operator 1, so both modulators feed the carrier side by side.

## 2. The string

An envelope on operator 1's index is the note's level. Exponential, with no sustain, it falls 60 dB in 3 seconds whether the key is held or not, as a plucked string does; the release, a quarter of a second, is the hand coming down on the string.

```calmsynth
insert envelope free
rename "free env1" "string env"
modulate "string env" level guitar "operator 1 index" 0 1
setting "string env" "decay shape" exponential
set "string env" attack 0.001
set "string env" decay 3
set "string env" sustain 0
set "string env" release 0.25
```

## 3. The tone envelope

A second envelope adds to operator 2's index, up to 2.2 more at the pluck, falling 60 dB in 2.5 seconds. Measured at E3 on the finished patch, at a velocity of 0.8, the sound's brightness, its spectral centroid, is about 1 kHz for the first fifth of a second, 750 Hz at 0.3 seconds, 330 Hz at half a second, and settles near 190 Hz as only operator 2's resting index is left: the bright pluck closing to a round, nylon tone while the level has fallen only a few decibels.

```calmsynth
insert envelope free
rename "free env1" "tone env"
modulate "tone env" level guitar "operator 2 index" 0 2.2
rename mod2 "tone depth"
setting "tone env" "decay shape" exponential
set "tone env" attack 0
set "tone env" decay 2.5
set "tone env" sustain 0
set "tone env" release 0.25
```

## 4. The pick

The pick is a click of upper partials in the first hundredth of a second. Operator 3 at three times the note pushes the carrier harder still for that moment: its envelope falls 60 dB in 0.08 seconds.

```calmsynth
insert envelope free
rename "free env1" "pick env"
modulate "pick env" level guitar "operator 3 index" 0 1.2
rename mod2 "pick depth"
setting "pick env" "decay shape" exponential
set "pick env" attack 0
set "pick env" decay 0.08
set "pick env" sustain 0
```

## 5. Velocity

A harder pluck is louder and brighter. The velocity adds to the tone depth's maximum, up to 1.5 more, and to the voice sum's dB, from -12 at the softest to 0.

```calmsynth
modulate note velocity "tone depth" maximum 0 1.5
modulate note velocity "voice sum" dB -12 0
```

## 6. A little room

A modest reverb after the voice sum, and the voice sum's dB for the patch's loudness.

```calmsynth
insert reverb before master audio
rename reverb1 room
set room decay 1.2
set room mix 0.1
set "voice sum" dB 5.5
```

## 7. Macros

Three macros: how bright the pluck is (bright, adding up to 1.5 to the tone depth), how long the string rings (ring, up to 4 seconds more, by a modulation renamed "ring amount"), and how much room (space).

```calmsynth
insert macro free
rename "free macro1" bright
modulate bright value "tone depth" maximum 0 1.5
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value "string env" decay 0 4
rename mod5 "ring amount"
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.4
save "patches/pluck/FM Nylon Guitar CL.calmsynth"
```

## 8. The family

Each of these starts from FM Nylon Guitar and changes one thing or a few.

### 8.1. FM Steel Guitar

Steel strings are brighter and ring longer than nylon. The tone envelope falls more slowly, the resting index is higher, and the string rings for 5 seconds.

```calmsynth
load "patches/pluck/FM Nylon Guitar CL.calmsynth"
set guitar "operator 2 index" 1.2
set "tone env" decay 4
set "string env" decay 5
set "voice sum" dB 1.5
save "patches/pluck/FM Steel Guitar CL.calmsynth"
```

### 8.2. FM Muted Guitar

The palm resting on the strings by the bridge stops them within half a second and takes the brightness with it: the muted chug and the funk scratch. The pick is softened too, as a muted note's click otherwise stands out of it, and the ring macro reaches only 0.6 seconds more, from muted to half-muted.

```calmsynth
load "patches/pluck/FM Nylon Guitar CL.calmsynth"
set "string env" decay 0.5
set "tone env" decay 0.2
set "pick depth" maximum 0.5
set "ring amount" maximum 0.6
set "voice sum" dB 8
save "patches/pluck/FM Muted Guitar CL.calmsynth"
```

### 8.3. FM Harp

A harp's strings are plucked with the fingertip, with no pick, and ring long. The pick goes, the tone envelope is gentler, and the string rings for 6 seconds.

```calmsynth
load "patches/pluck/FM Nylon Guitar CL.calmsynth"
set "pick depth" maximum 0
set "tone depth" maximum 1.2
set "string env" decay 6
set "string env" release 1
set "voice sum" dB 1.5
save "patches/pluck/FM Harp CL.calmsynth"
```
