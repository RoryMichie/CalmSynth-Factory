# Berlin Sequence

The Berlin school, Tangerine Dream and Klaus Schulze in the seventies, built whole pieces on a sixteen-step analogue sequencer looping under a bass synthesizer: a pedal note on every other sixteenth, the steps between climbing the chord, and a hand slowly turning the filter while it ran. This patch is that sequencer and that hand. Hold one key and it plays sixteen sixteenths round and round on it.

It has two ideas. The first is the sequence: a clock, a counter of sixteen, and a map of sixteen pitches. The second is an accent that falls every third sixteenth, from a second counter of three on the same clock. Sixteen is not a multiple of three, so the accent lands on a different step each time round, and the line seems to change while every note stays the same: a polymeter, the oldest trick of the style.

## 1. The clock and the counter

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A square LFO at 8 Hz, tempo synced, ticks sixteenths: at 120 beats a minute a sixteenth is an eighth of a second, and tempo sync keeps it so at any tempo. It restarts with every note. The counter counts its ticks to sixteen and round again; its step output goes from 0 at the first tick to 1 at the sixteenth, in fifteenths. The key's gate resets it, so a new note always starts at the first step.

```calmsynth
new "Berlin Sequence.calmsynth"
replace WT1 saw
insert square free
rename "free VA1" clock
set clock frequency 8
setting clock "tempo sync" on
setting clock retrigger "every note"
insert counter free
rename "free counter1" counter
setting counter count 16
connect clock audio counter trigger
connect note gate counter reset
```

## 2. The sequence

A map of sixteen entries turns each step into a pitch. Each entry's in is its step, in fifteenths from 0 to 1; its out is semitones above the key. Every odd step is the key itself, the pedal; the even steps climb a minor chord and its seventh, an octave, a fifth, a minor seventh, the octave, then the minor tenth, the octave, the fifth, and a last turn between the seventh and the fifth. The map's output declares its lowest and highest outs, 0 and 15, so a modulation of the saw's pitch from 0 to 15 passes them through as they are.

```calmsynth
insert map free
rename "free map1" sequence
setting sequence entries 16
set sequence "entry 1 in" 0
set sequence "entry 1 out" 0
set sequence "entry 2 in" 0.066667
set sequence "entry 2 out" 12
set sequence "entry 3 in" 0.133333
set sequence "entry 3 out" 0
set sequence "entry 4 in" 0.2
set sequence "entry 4 out" 7
set sequence "entry 5 in" 0.266667
set sequence "entry 5 out" 0
set sequence "entry 6 in" 0.333333
set sequence "entry 6 out" 10
set sequence "entry 7 in" 0.4
set sequence "entry 7 out" 0
set sequence "entry 8 in" 0.466667
set sequence "entry 8 out" 12
set sequence "entry 9 in" 0.533333
set sequence "entry 9 out" 0
set sequence "entry 10 in" 0.6
set sequence "entry 10 out" 15
set sequence "entry 11 in" 0.666667
set sequence "entry 11 out" 0
set sequence "entry 12 in" 0.733333
set sequence "entry 12 out" 12
set sequence "entry 13 in" 0.8
set sequence "entry 13 out" 0
set sequence "entry 14 in" 0.866667
set sequence "entry 14 out" 7
set sequence "entry 15 in" 0.933333
set sequence "entry 15 out" 10
set sequence "entry 16 in" 1
set sequence "entry 16 out" 7
connect counter step sequence in
modulate sequence out VA1 pitch 0 15
```

## 3. The notes

The amplitude envelope is gated by the clock, so it opens at each tick and releases when the square goes low halfway through. A sustain of 0.7 holds the note at its level while the gate is open, and the 50 ms release joins it nearly to the next: the notes are short and even, as a sequencer's are.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
connect clock audio "amp env" gate
set "amp env" attack 0.002
set "amp env" decay 0.1
set "amp env" sustain 0.7
set "amp env" release 0.05
```

## 4. The filter

A ladder low pass at 300 Hz with a Q of 3, close to its whistle, and 6 dB of drive, which thickens the saw and rounds the peaks the resonance throws up; and a filter envelope gated by the clock opening it by 1200 Hz at each tick and closing within a quarter of a second. The filter envelope is one-shot: the gate only starts it, and it falls through its whole decay however soon the gate closes, so its decay, and not the tick's length, is how long the pluck takes. Every note gets the same small pluck; the accent will set some apart.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 300
set filter Q 3
set filter drive 6
insert envelope free
rename "free env1" "filter env"
connect clock audio "filter env" gate
modulate "filter env" level filter cutoff 0 1200
rename mod3 "filter depth"
setting "filter env" "decay shape" exponential
setting "filter env" mode one-shot
set "filter env" decay 0.25
set "filter env" sustain 0
```

## 5. The accent in three

A second counter on the same clock, with a count of 3, lets through only the first of every three ticks. Its out is the tick's own gate, so an envelope gated by it opens on every third sixteenth only. That envelope opens the filter by a further 1500 Hz and lifts the voice sum by 3 dB. Over sixteen steps the accents fall on steps 1, 4, 7, 10, 13, and 16, then 3, 6, 9, and so on the next time round: the same sequence, phrased three ways, coming back to where it began every three times round, every three bars.

```calmsynth
insert counter free
rename "free counter1" accent
setting accent count 3
connect clock audio accent trigger
connect note gate accent reset
insert envelope free
rename "free env1" "accent env"
connect accent out "accent env" gate
setting "accent env" "decay shape" exponential
set "accent env" decay 0.3
set "accent env" sustain 0
modulate "accent env" level filter cutoff 0 1500
rename mod3 "accent depth"
modulate "accent env" level "voice sum" dB 0 3
```

## 6. The hand on the cutoff

A triangle LFO, tempo synced at 0.125 Hz, one cycle every four bars, moves the cutoff from 200 Hz below its rest to 600 Hz above: the slow opening and closing that a player on the filter knob gave every Berlin sequence. A sequence is one note at a time, so the patch is mono, retriggering each new key. An echo of a dotted eighth, crossing half of each repeat to the other side, is the tape delay the style lived in, kept modest.

```calmsynth
insert triangle free
rename "free VA1" sweep
setting sweep "tempo sync" on
set sweep frequency 0.125
modulate sweep audio filter cutoff -200 600
mono retrigger
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -8
set echo1 mix 0.12
set echo1 "high cut" 3000
set echo1 cross 0.5
set "voice sum" dB 3
```

## 7. Macros

The cutoff, how hard the accents open the filter (punch), how long each note lasts (length: the filter's pluck closes more slowly, and the release joins each note to the next), and the echo, which raises the mix and the feedback together so that the repeats grow longer as well as louder.

```calmsynth
insert macro free
rename "free macro1" cutoff
modulate cutoff value filter cutoff 0 3000
insert macro free
rename "free macro1" punch
setting punch macro 2
modulate punch value "accent depth" maximum 0 4000
insert macro free
rename "free macro1" length
setting length macro 3
modulate length value "filter env" decay 0 0.5
modulate length value "amp env" release 0 0.15
insert macro free
rename "free macro1" echo
setting echo macro 4
modulate echo value echo1 mix 0 0.3
modulate echo value echo1 feedback 0 4
save "patches/bass/Berlin Sequence CL.calmsynth"
```

## 8. The family

### 8.1. Berlin Sequence Five

The accent counter counts five. Sixteen against five takes five times round to come back, so the accents wander for five bars before they repeat.

```calmsynth
load "patches/bass/Berlin Sequence CL.calmsynth"
setting accent count 5
save "patches/bass/Berlin Sequence Five CL.calmsynth"
```

### 8.2. Berlin Sequence Dark

The cutoff down to 150 Hz, the filter envelope opening only 500 Hz, and the resonance at 1.5: the sequence sits under a mix as a pulse, and only the accents speak.

```calmsynth
load "patches/bass/Berlin Sequence CL.calmsynth"
set filter cutoff 150
set "filter depth" maximum 500
set filter Q 1.5
save "patches/bass/Berlin Sequence Dark CL.calmsynth"
```

### 8.3. Berlin Sequence Square

The saw becomes a square, which has only odd harmonics: the sequence is hollower and woodier, nearer the sound of a modular's pulse oscillator. A square's fundamental is twice a saw's, 6 dB louder, so the voice sum comes down 4.5 dB to match.

```calmsynth
load "patches/bass/Berlin Sequence CL.calmsynth"
setting VA1 shape square
set "voice sum" dB -1.5
save "patches/bass/Berlin Sequence Square CL.calmsynth"
```
