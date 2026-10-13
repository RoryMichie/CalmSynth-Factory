# Saw Arp

An arpeggiator is a clock, a counter, and a table. The clock ticks sixteenths; the counter counts the ticks round and round, eight to half a bar; and the table says which note each count plays. Hold one key and the patch plays a pattern on it, transposed to wherever the key is. Hold a chord and each key plays the pattern in parallel. Nothing here is a sequencer module: it is an LFO and two logic modules wired the way a modular synthesizer's arpeggio is, and every part of it can be changed while it plays.

The sound under it is the plainest pluck there is: a saw through a ladder low pass, with the clock opening an envelope on the amplitude and another on the cutoff at every tick.

## 1. The clock

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A square LFO is the clock. Inserted free, a VA oscillator is a global LFO at 2 Hz with no edge smoothing, so its square is exactly 1 for the first half of each cycle and -1 for the second. A gate opens at 0.5, so the square is a gate open for the first half of each tick. At 8 Hz with tempo sync on, a tick is a sixteenth: tempo sync multiplies hertz by the tempo over 120, and at 120 a sixteenth lasts an eighth of a second. Retrigger on every note starts the clock afresh when a key goes down, so the first tick falls with the key.

```calmsynth
new "Saw Arp.calmsynth"
replace WT1 saw
insert square free
rename "free VA1" clock
set clock frequency 8
setting clock "tempo sync" on
setting clock retrigger "every note"
```

## 2. The counter

The counter counts the clock's openings. Its step output says where in its count the latest one fell, from 0 at the first to 1 at the last: with a count of 8, it steps through 0, 1/7, 2/7, and so on to 1, and round again every eight sixteenths, half a bar. The key's gate goes to its reset, so every new note starts the pattern from its first step. The reset makes the counter follow the note, and so it is per voice: each key held has a count of its own.

```calmsynth
insert counter free
rename "free counter1" counter
setting counter count 8
connect clock audio counter trigger
connect note gate counter reset
```

## 3. The pattern

A map looks its input up in a table of entries. Its eight entries take the counter's eight steps in, at 0, 1/7, 2/7 and so on, and give out a pitch in semitones for each. With lookup nearest, each step finds its own entry even where a seventh is not written to the last digit. The pattern climbs a minor chord over an octave and a half and comes back: the root, the fifth, the octave, the minor tenth, the twelfth, then down by the tenth, the octave, and the fifth.

The map's output declares the lowest and highest of its entries' outs, 0 and 19, so modulating the oscillator's pitch from 0 to 19 passes the semitones through unchanged.

```calmsynth
insert map free
rename "free map1" pattern
setting pattern entries 8
set pattern "entry 1 in" 0
set pattern "entry 1 out" 0
set pattern "entry 2 in" 0.142857
set pattern "entry 2 out" 7
set pattern "entry 3 in" 0.285714
set pattern "entry 3 out" 12
set pattern "entry 4 in" 0.428571
set pattern "entry 4 out" 15
set pattern "entry 5 in" 0.571429
set pattern "entry 5 out" 19
set pattern "entry 6 in" 0.714286
set pattern "entry 6 out" 15
set pattern "entry 7 in" 0.857143
set pattern "entry 7 out" 12
set pattern "entry 8 in" 1
set pattern "entry 8 out" 7
connect counter step pattern in
modulate pattern out VA1 pitch 0 19
```

The saw now plays the pattern, but as one unbroken tone that changes pitch every sixteenth.

## 4. A note at every tick

An envelope's gate input follows whatever is connected to it while the key is held. Connect the clock to it, and the envelope opens at every tick and closes halfway through, when the square goes low. On the voice sum's amplitude, it multiplies the saw from 0 to 1: each tick is now a note. An exponential decay of 0.6 seconds falls about 3 dB in the half-tick the gate is open, and the release of 0.15 seconds lets each note end before the next rather than being cut off.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
connect clock audio "amp env" gate
set "amp env" attack 0.002
setting "amp env" "decay shape" exponential
set "amp env" decay 0.6
set "amp env" sustain 0
set "amp env" release 0.15
```

## 5. The pluck

A ladder low pass at 24 dB an octave, its cutoff at 400 Hz with key tracking of 1, so that the cutoff follows the note: 400 Hz at the A above middle C, half that an octave down. A second envelope, also gated by the clock, throws the cutoff open by up to 3000 Hz at each tick and lets it fall within a third of a second, which is what makes each note a pluck and not a beep. The filter envelope is one-shot: the tick's gate only starts it, and it falls through its whole decay however soon the gate closes, so the decay sets the pluck. A Q of 2 gives the filter's fall a little vowel.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 400
set filter Q 2
setting filter "key tracking" 1
insert envelope free
rename "free env1" "filter env"
connect clock audio "filter env" gate
modulate "filter env" level filter cutoff 0 3000
rename mod3 "filter depth"
setting "filter env" "decay shape" exponential
setting "filter env" mode one-shot
set "filter env" attack 0.001
set "filter env" decay 0.3
set "filter env" sustain 0
```

## 6. Velocity and the echo

How hard the key is struck opens the filter further, by up to 2000 Hz more, through the filter depth's maximum: a held arpeggio is brighter for a firm hand. An echo after the voice sum, tempo synced at 0.375 seconds, a dotted eighth, crosses half of each repeat to the other side, so the repeats fall between the sixteenths and spread the pattern across the stereo field. Its high cut at 4 kHz darkens each repeat, and its mix of 0.15 keeps it modest. The voice sum's dB sets the loudness.

```calmsynth
modulate note velocity "filter depth" maximum 0 2000
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -8
set echo1 mix 0.15
set echo1 "high cut" 4000
set echo1 cross 0.5
set "voice sum" dB 3
```

## 7. Macros

Four macros: how bright each pluck is, how long each note rings, how much it honks, and how much echo. Length raises the sustain, so a note holds its level while the tick's gate is open, and lengthens the release, so it rings on into the next: at the top the notes run together. Echo raises the mix and the feedback together, from 8 dB lost a repeat to 4, so the repeats grow in number as well as level.

```calmsynth
insert macro free
rename "free macro1" brightness
modulate brightness value "filter depth" maximum 0 5000
insert macro free
rename "free macro1" length
setting length macro 2
modulate length value "amp env" sustain 0 0.6
modulate length value "amp env" release 0 0.3
insert macro free
rename "free macro1" resonance
setting resonance macro 3
modulate resonance value filter Q 0 2
insert macro free
rename "free macro1" echo
setting echo macro 4
modulate echo value echo1 mix 0 0.3
modulate echo value echo1 feedback 0 4
save "patches/pluck/Saw Arp CL.calmsynth"
```

## 8. The family

Each starts from Saw Arp and changes the pattern or the clock.

### 8.1. Saw Arp Major

The same contour on a major chord: the thirds become major, the tenth 16 semitones where it was 15, and the last step a third where it was a fifth, so the pattern leads back into its root.

```calmsynth
load "patches/pluck/Saw Arp CL.calmsynth"
set pattern "entry 4 out" 16
set pattern "entry 6 out" 16
set pattern "entry 8 out" 4
save "patches/pluck/Saw Arp Major CL.calmsynth"
```

### 8.2. Saw Arp Triplet

The clock at 12 Hz ticks sixteenth-note triplets, twelve to the bar's half where there were eight. The pattern is still eight notes long, so it begins on a different beat each time round: eight against the six of each beat, a cross-rhythm that comes back to the downbeat once a bar, after three times round.

```calmsynth
load "patches/pluck/Saw Arp CL.calmsynth"
set clock frequency 12
save "patches/pluck/Saw Arp Triplet CL.calmsynth"
```

### 8.3. Saw Arp Eighths

At 4 Hz the clock ticks eighths, and each note has twice as long. The filter envelope's decay is doubled with it, so each note closes over the same share of its length, and the echo moves to a dotted quarter, 0.75 seconds. Notes half as often measure quieter, so the voice sum comes up 1.5 dB.

```calmsynth
load "patches/pluck/Saw Arp CL.calmsynth"
set clock frequency 4
set "filter env" decay 0.6
set echo1 time 0.75
set "voice sum" dB 4.5
save "patches/pluck/Saw Arp Eighths CL.calmsynth"
```
