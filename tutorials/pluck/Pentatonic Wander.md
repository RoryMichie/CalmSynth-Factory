# Pentatonic Wander

A held key that improvises: at every sixteenth a coin is tossed for whether a note is played, and a die is thrown for which note, and the die only has the notes of a minor pentatonic scale on it. Nothing repeats on purpose, and nothing is out of key. The ideas are two. A probability gate decides which ticks of a clock become notes. A sample and hold draws a random value at every tick, and a map, set as a pitch quantizer, moves it to the nearest note of the scale.

The sound is a sine with a second sine an octave up bending its phase, the classic two-operator FM of a bell or a kalimba, through an echo and a little reverb.

## 1. The clock and the coin

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A square LFO at 8 Hz, tempo synced and restarting with each note, ticks sixteenths. The probability gate sends each opening of its trigger to its output a with its probability, or else to b. At a probability of 0.6, three ticks in five go to a, at random. Its draws come from a stream seeded the same way every time, so a render from the start is the same each time it is made; within one performance the stream runs on, and each held note plays a different line.

```calmsynth
new "Pentatonic Wander.calmsynth"
replace WT1 saw
setting VA1 shape sine
insert square free
rename "free VA1" clock
set clock frequency 8
setting clock "tempo sync" on
setting clock retrigger "every note"
insert "probability gate" free
rename "free chance1" chance
connect clock audio chance trigger
set chance probability 0.6
```

## 2. The notes

The amplitude envelope is gated by the probability gate's a, so it opens only on the ticks that went that way; the others are rests. An exponential decay of 0.9 seconds and an exponential release of 0.4 let each note ring on after its gate closes, so the notes overlap a little, as a struck instrument's do.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
connect chance a "amp env" gate
set "amp env" attack 0.002
setting "amp env" "decay shape" exponential
set "amp env" decay 0.9
set "amp env" sustain 0
setting "amp env" "release shape" exponential
set "amp env" release 0.4
```

## 3. The die

A sample and hold draws a random value from -1 to 1 at its frequency and holds it. At 8 Hz with tempo sync, restarting with the note, it draws at the same instants as the clock ticks. A constant is a summing point: resting at 0, with the random value modulated onto it from -12 to 12, its output is a pitch in semitones, anywhere within an octave either side of the key.

```calmsynth
insert "sample and hold" free
rename "free S&H1" random
set random frequency 8
setting random "tempo sync" on
setting random retrigger "every note"
insert constant free
rename "free const1" semitones
set semitones value 0
modulate random audio semitones value -12 12
```

## 4. The quantizer

A map with lookup nearest gives out the entry whose in is nearest what comes in. With an entry for every note of the scale, its in and its out the same number of semitones, it is a pitch quantizer: any pitch in, the nearest note of the scale out. Here the scale is C minor pentatonic over two octaves, from an octave below the key to an octave above: -12, -9, -7, -5, -2, 0, 3, 5, 7, 10, and 12. The map's output declares its lowest and highest outs, -12 and 12, so modulating the sine's pitch from -12 to 12 passes the notes through as they are.

Each note is played as often as the share of the span that is nearer to it than to any other: a note with a wide gap on either side is chosen more often than one with narrow ones. The root, with gaps of 2 and 3 either side, is chosen about one draw in ten; the octaves at the ends, with only the half gap inside them, about six draws in a hundred.

```calmsynth
insert map free
rename "free map1" scale
connect semitones out scale in
setting scale entries 11
set scale "entry 1 in" -12
set scale "entry 1 out" -12
set scale "entry 2 in" -9
set scale "entry 2 out" -9
set scale "entry 3 in" -7
set scale "entry 3 out" -7
set scale "entry 4 in" -5
set scale "entry 4 out" -5
set scale "entry 5 in" -2
set scale "entry 5 out" -2
set scale "entry 6 in" 0
set scale "entry 6 out" 0
set scale "entry 7 in" 3
set scale "entry 7 out" 3
set scale "entry 8 in" 5
set scale "entry 8 out" 5
set scale "entry 9 in" 7
set scale "entry 9 out" 7
set scale "entry 10 in" 10
set scale "entry 10 out" 10
set scale "entry 11 in" 12
set scale "entry 11 out" 12
modulate scale out VA1 pitch -12 12
```

## 5. The bell

A second sine, put before the first's phase input, bends the first's phase: phase modulation, as the DX7 did it. Inserted there it comes as an LFO, so it is made per voice, following the key, an octave up, and given the scale's pitch too, so that it stays an octave above whatever note is played. A ratio of 2 gives a hollow, bright tone between a bell and a kalimba. Its depth, renamed fm depth, swings the phase by 0.08 of a cycle either way, and velocity adds up to 0.12 more each way, so a harder note is brighter.

```calmsynth
insert sine before VA1 phase
rename VA2 modulator
voicing modulator per-voice
setting modulator "key tracking" 1
setting modulator retrigger "every note"
set modulator pitch 12
modulate scale out modulator pitch -12 12
rename mod4 "fm depth"
set "fm depth" minimum -0.08
set "fm depth" maximum 0.08
modulate note velocity "fm depth" maximum 0 0.12
modulate note velocity "fm depth" minimum 0 -0.12
```

## 6. Space

An echo of a dotted eighth crosses most of each repeat to the other side, so the repeats fall between the sixteenths and answer the phrase from the far side; then a little of the reverb. Both are modest; a macro brings more. The voice sum's dB sets the loudness.

```calmsynth
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -7
set echo1 mix 0.2
set echo1 cross 0.6
set echo1 "high cut" 5000
insert reverb before master audio
set reverb1 mix 0.15
set "voice sum" dB 3
```

## 7. Macros

Density raises the probability from 0.6 to 1, every tick a note at the top. Brightness widens the FM depth. Length lengthens the decay and release, from a pluck to a bell. Space raises the echo's and the reverb's mixes.

```calmsynth
insert macro free
rename "free macro1" density
modulate density value chance probability 0 0.4
insert macro free
rename "free macro1" brightness
setting brightness macro 2
modulate brightness value "fm depth" maximum 0 0.25
modulate brightness value "fm depth" minimum 0 -0.25
insert macro free
rename "free macro1" length
setting length macro 3
modulate length value "amp env" decay 0 3
modulate length value "amp env" release 0 1.5
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value echo1 mix 0 0.25
modulate space value reverb1 mix 0 0.3
save "patches/pluck/Pentatonic Wander CL.calmsynth"
```

## 8. The family

### 8.1. Pentatonic Wander Major

The map's entries moved to the major pentatonic: -12, -10, -8, -5, -3, 0, 2, 4, 7, 9, and 12. The same draws, the same rhythm, in a brighter key.

```calmsynth
load "patches/pluck/Pentatonic Wander CL.calmsynth"
set scale "entry 2 in" -10
set scale "entry 2 out" -10
set scale "entry 3 in" -8
set scale "entry 3 out" -8
set scale "entry 5 in" -3
set scale "entry 5 out" -3
set scale "entry 7 in" 2
set scale "entry 7 out" 2
set scale "entry 8 in" 4
set scale "entry 8 out" 4
set scale "entry 10 in" 9
set scale "entry 10 out" 9
save "patches/pluck/Pentatonic Wander Major CL.calmsynth"
```

### 8.2. Pentatonic Wander Hirajoshi

The Japanese hirajoshi scale, 0, 2, 3, 7, and 8: two semitone steps make it darker and more angular than either pentatonic. Its gaps of four semitones, below the root and below the fifth, give the root the widest share of the draws, and the pairs a semitone apart, 2 and 3, 7 and 8, are heard as one note leaning on the next.

```calmsynth
load "patches/pluck/Pentatonic Wander CL.calmsynth"
set scale "entry 2 in" -10
set scale "entry 2 out" -10
set scale "entry 3 in" -9
set scale "entry 3 out" -9
set scale "entry 5 in" -4
set scale "entry 5 out" -4
set scale "entry 7 in" 2
set scale "entry 7 out" 2
set scale "entry 8 in" 3
set scale "entry 8 out" 3
set scale "entry 10 in" 8
set scale "entry 10 out" 8
save "patches/pluck/Pentatonic Wander Hirajoshi CL.calmsynth"
```

### 8.3. Pentatonic Wander Sparse

The clock and the sample and hold at 4 Hz, eighths, and a probability of 0.35: a few notes in each bar, with long gaps between them, and a longer ring. The echo moves to a dotted quarter to match, and the voice sum comes up 1.5 dB for the fewer notes.

```calmsynth
load "patches/pluck/Pentatonic Wander CL.calmsynth"
set clock frequency 4
set random frequency 4
set chance probability 0.35
set "amp env" decay 2
set echo1 time 0.75
set "voice sum" dB 4.5
save "patches/pluck/Pentatonic Wander Sparse CL.calmsynth"
```
