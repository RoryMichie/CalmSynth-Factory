# Sine Pluck

A sine wave has one harmonic and no edge, so on its own it starts as softly as it sustains. Sweep its pitch down from a few octaves above the note in the first hundredth of a second and the ear hears that sweep not as a pitch but as a click: the attack of a struck thing. A pitch envelope on a sine is the whole idea here, and it is how many a drum machine's kick and a great many plucks and blips are made. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. A sine that dies away

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Set the oscillator's shape to sine. An envelope on the voice sum's amplitude, multiplying it from 0 to 1, shapes each note. With the decay shape exponential and a sustain of 0, the note falls away the way a plucked or struck thing does, fastest at first: the 0.9 seconds is the time to fall 60 dB. The short release lets a note held past its decay end cleanly.

```calmsynth
new "Sine Pluck.calmsynth"
replace WT1 saw
setting VA1 shape sine
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" "decay shape" exponential
set "amp env" attack 0.001
set "amp env" decay 0.9
set "amp env" sustain 0
set "amp env" release 0.15
```

Played now, it is a soft sine that fades: a note with no front.

## 2. The pitch envelope

A second envelope adds to the oscillator's pitch, in semitones. At the start of each note the envelope is at 1, so the pitch is the note plus the modulation's maximum; as the envelope falls, the pitch falls back to the note. Its attack is 0, so the sweep starts at the top at once, and its decay is exponential and very short, 0.03 seconds to fall 60 dB, so the pitch is within a semitone of the note after about 15 milliseconds. Too short to hear as a sweep, it is heard as a click with a pitch to it.

```calmsynth
insert envelope free
rename "free env1" "pitch env"
modulate "pitch env" level VA1 pitch 0 12
rename mod2 "click depth"
setting "pitch env" "decay shape" exponential
set "pitch env" attack 0
set "pitch env" decay 0.03
set "pitch env" sustain 0
```

The modulation's maximum, 12 semitones, is how far above the note the sweep starts, and so how bright the click is. The modulation is renamed "click depth" so that the velocity and a macro can reach it.

## 3. Velocity

A player striking harder expects a harder attack and a louder note. The note's velocity adds to the click depth's maximum, from 0 at the softest to 30 semitones at the hardest, so a note at a velocity of 0.8 sweeps down from 36 semitones, three octaves, and a soft one from little more than one. It also adds to the voice sum's dB, from -12 at the softest to 0 at the hardest.

```calmsynth
modulate note velocity "click depth" maximum 0 30
modulate note velocity "voice sum" dB -12 0
```

## 4. A little room

A modest reverb after the voice sum, which is global, lets the plucks ring into a space without washing them out. Its decay of 1.2 seconds and a mix of 0.12 keep the patch dry enough to mix. The voice sum's dB sets the patch's loudness for browsing: a lone sine is quiet for its peak, so it comes up 7 dB.

```calmsynth
insert reverb before master audio
rename reverb1 room
set room decay 1.2
set room mix 0.12
set "voice sum" dB 7
```

## 5. Macros

Three macros: how hard the click is (click), how long the note rings (length, up to 1.5 seconds more), and how much room (space). Each adds to what it moves, so at 0 the patch is as built above.

```calmsynth
insert macro free
rename "free macro1" click
modulate click value "click depth" maximum 0 24
insert macro free
rename "free macro1" length
setting length macro 2
modulate length value "amp env" decay 0 1.5
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.3
save "patches/pluck/Sine Pluck CL.calmsynth"
```

## 6. The family

Each of these starts from Sine Pluck and changes one thing.

### 6.1. Sine Pluck Pew

Lengthen the pitch envelope's decay to a fifth of a second and the sweep is slow enough to hear as a sweep: the laser "pew" of video games and dub sirens. The click depth comes down a little, as a long sweep from three octaves up is shrill.

```calmsynth
load "patches/pluck/Sine Pluck CL.calmsynth"
set "pitch env" decay 0.2
set "click depth" maximum 6
save "patches/pluck/Sine Pluck Pew CL.calmsynth"
```

### 6.2. Sine Pluck Triangle

A triangle in place of the sine adds the odd harmonics, falling 12 dB an octave: the same click and fall, with a hollow, woody body like a toy xylophone. The triangle's harmonics are spread over more of the spectrum for the same peak, so it comes up a decibel.

```calmsynth
load "patches/pluck/Sine Pluck CL.calmsynth"
setting VA1 shape triangle
set "voice sum" dB 8
save "patches/pluck/Sine Pluck Triangle CL.calmsynth"
```

### 6.3. Sine Pluck Long

A long decay makes the pluck a soft, round key that rings for seconds, the click its only edge: a sine piano for chords. Notes now ring into each other, so the voice sum comes down to keep the patch as loud as the rest.

```calmsynth
load "patches/pluck/Sine Pluck CL.calmsynth"
set "amp env" decay 3
set "amp env" release 0.4
set "voice sum" dB 2.5
save "patches/pluck/Sine Pluck Long CL.calmsynth"
```
