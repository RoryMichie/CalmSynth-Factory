# Disco Octave Bass

The disco bass line that jumps an octave on every off-beat eighth, root and octave and root and octave, is one of the most played patterns there is. Here one held key plays it. The idea is the flip-flop: a module whose output changes over every time its trigger opens, so it divides a clock by two. Fed eighths, it is high on one eighth and low on the next, and that is the octave.

## 1. The clock

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A square LFO, inserted free, with no edge smoothing, is a gate open for the first half of each cycle. At 4 Hz with tempo sync, a cycle is an eighth note at any tempo: tempo sync multiplies hertz by the tempo over 120, and at 120 an eighth lasts a quarter of a second. It restarts with each note, so the first eighth falls with the key.

```calmsynth
new "Disco Octave Bass.calmsynth"
replace WT1 saw
insert square free
rename "free VA1" clock
set clock frequency 4
setting clock "tempo sync" on
setting clock retrigger "every note"
```

## 2. The flip-flop

The flip-flop's output is -1 or 1, and it changes over each time its trigger opens. It is sent low when a note begins, and the clock opening with the note flips it straight to high, so the first eighth is high, the second low, and so on. Its output modulates the saw's pitch from 12 at -1 to 0 at 1: high is the root, low the octave above. The flip-flop smooths its steps as an oscillator smooths its edges, which is what lets the same module be a sub-oscillator at audio rates; here the smoothing is one sample wide and is not heard.

```calmsynth
insert flip-flop free
rename "free flip1" octave
connect clock audio octave trigger
modulate octave audio VA1 pitch 12 0
```

## 3. The notes

The amplitude envelope and a filter envelope are both gated by the clock, so each eighth is a note. The amplitude falls exponentially towards a sustain of 0.3 and releases in 60 ms when the gate closes halfway through the eighth: short notes with air between them, which is what makes the line bounce. The filter is the ladder at 12 dB an octave, gentler than the 24 dB one, at 350 Hz with a Q of 1.2. Its envelope is one-shot, so each tick starts it and it falls through its whole 0.35 seconds; it opens the cutoff by up to 2500 Hz. The ladder's drive of 10 dB rounds the tops of the notes and thickens them, as a mixing desk's preamp pushed a little did on the records.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
connect clock audio "amp env" gate
set "amp env" attack 0.002
setting "amp env" "decay shape" exponential
set "amp env" decay 0.8
set "amp env" sustain 0.3
set "amp env" release 0.06
insert "ladder low pass 12 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 350
set filter Q 1.2
set filter drive 10
insert envelope free
rename "free env1" "filter env"
connect clock audio "filter env" gate
setting "filter env" mode one-shot
setting "filter env" "decay shape" exponential
set "filter env" decay 0.35
set "filter env" sustain 0
modulate "filter env" level filter cutoff 0 2500
rename mod3 "pluck depth"
```

## 4. Playing it

A bass line is one note at a time, mono with every key retriggering, so a new key starts the octave pattern on its root. Velocity opens the filter's pluck further, by up to 2000 Hz, for a line that answers a firm hand. The voice sum's dB sets the loudness.

```calmsynth
mono retrigger
modulate note velocity "pluck depth" maximum 0 2000
set "voice sum" dB 6
```

## 5. Macros

How far the pluck opens the filter, where the filter rests, and how long the notes are: length raises the sustain and the release together, so the eighths join.

```calmsynth
insert macro free
rename "free macro1" pluck
modulate pluck value "pluck depth" maximum 0 4000
insert macro free
rename "free macro1" cutoff
setting cutoff macro 2
modulate cutoff value filter cutoff 0 1200
insert macro free
rename "free macro1" length
setting length macro 3
modulate length value "amp env" sustain 0 0.6
modulate length value "amp env" release 0 0.15
save "patches/bass/Disco Octave Bass CL.calmsynth"
```

## 6. The family

### 6.1. Disco Octave Bass Fifth

A second flip-flop, triggered by the first, flips every time the first goes high: every other pair of eighths. Two flip-flops in a chain are a binary counter of four. Its output adds a fifth, 7 semitones on its high half, so the line runs root, octave, fifth, and the fifth's octave, and round.

```calmsynth
load "patches/bass/Disco Octave Bass CL.calmsynth"
insert flip-flop free
rename "free flip1" fifth
connect octave audio fifth trigger
modulate fifth audio VA1 pitch 7 0
save "patches/bass/Disco Octave Bass Fifth CL.calmsynth"
```

### 6.2. Disco Octave Bass Sixteenths

The clock at 8 Hz ticks sixteenths, and the octave jumps twice as fast: the busier line of later disco and of French house. The filter's pluck is shortened with it.

```calmsynth
load "patches/bass/Disco Octave Bass CL.calmsynth"
set clock frequency 8
set "filter env" decay 0.2
save "patches/bass/Disco Octave Bass Sixteenths CL.calmsynth"
```

### 6.3. Disco Octave Bass Square

The saw becomes a square, hollow with only odd harmonics, and the filter's resting cutoff comes down to 250 Hz: a rounder line that leaves the mids to the guitars. A square's fundamental is louder than a saw's, so the voice sum comes down 3 dB.

```calmsynth
load "patches/bass/Disco Octave Bass CL.calmsynth"
setting VA1 shape square
set filter cutoff 250
set "voice sum" dB 3
save "patches/bass/Disco Octave Bass Square CL.calmsynth"
```
