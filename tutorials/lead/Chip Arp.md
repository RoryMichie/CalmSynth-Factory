# Chip Arp

A sound chip with three channels cannot hold a chord and play a melody and a bass line too. The tracker's answer is the arpeggio effect: one channel plays the chord's notes one after another, so fast that the ear hears the chord, shimmering, rather than the notes. One key is held and the tracker steps through a list of intervals, the root, the third, the fifth, the root again, once every frame or two of the game's sixty a second. Here a clock, a counter, and a map do the tracker's work, under the NES pulse of NES Pulse Lead.

## 1. The pulse

The sound is the NES's 25 percent pulse, made as in NES Pulse Lead, sections 1 and 2: a table of three pulses by formula, played aliased, stepping between frames.

```calmsynth
new "Chip Arp.calmsynth"
replace VA1 wavetable
rename WT1 pulse
table wave pulse "if(x < 0.5 / 2 ^ (frame - 1), 1, -1) - (1 / 2 ^ (frame - 1) - 1)" --frames 1-3
table rename pulse "NES pulses"
setting pulse quality aliased
setting pulse interpolation "instant step"
set pulse frame 0.5
```

## 2. The clock and the counter

A square LFO is the clock: each time it rises it is a tick of the tracker. Made per voice and restarting with every note, it rises at the note's very first sample, so the arpeggio always begins on the root. At 20 Hz it ticks every three frames of a 60 Hz console.

The counter counts the clock's ticks. Its step output says where in its count the latest tick fell: with a count of 3 it gives 0, then 0.5, then 1, then 0 again, one value a tick. The counter's trigger is a gate, opening when the square rises past 0.5, so the square connects to it straight.

```calmsynth
insert square free
rename "free VA1" clock
voicing clock per-voice
setting clock retrigger "every note"
set clock frequency 20
insert counter free
rename "free counter1" counter
setting counter count 3
connect clock audio counter trigger
```

## 3. The map of intervals

A map turns the counter's step into an interval in semitones. With three entries, at 0, 0.5, and 1, giving out 0, 4, and 7, it is a major triad: root, major third, fifth. Its lookup, nearest, gives exactly an entry's out for each step and nothing between. Its out is modulated onto the pulse's pitch from 0 to 7, the map's own lowest and highest, so the semitones pass through unchanged. The modulation, renamed "intervals", takes its ends from the map's lowest and highest out as they stand, so when a chord's widest interval changes, its maximum is set to the same number.

```calmsynth
insert map free
rename "free map1" chord
setting chord entries 3
set chord "entry 1 in" 0
set chord "entry 1 out" 0
set chord "entry 2 in" 0.5
set chord "entry 2 out" 4
set chord "entry 3 in" 1
set chord "entry 3 out" 7
connect counter step chord in
modulate chord out pulse pitch 0 7
rename mod1 intervals
```

The chord is now in the map's entries, and any chord is three numbers: 0, 3, 7 for minor, 0, 5, 7 for a suspended fourth, 0, 7, 12 for a fifth and octave. A count of 4 and a fourth entry make a four-note chord; the ins are then 0, 1/3, 2/3, and 1, where the counter's step falls.

## 4. Envelope and playing

The arpeggio is one channel, so the patch is mono: one key at a time, each starting the arpeggio afresh. A volume that falls a little over the first half second and holds suits a held chord.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.002
set "amp env" decay 0.5
set "amp env" sustain 0.6
set "amp env" release 0.06
mono retrigger
set "voice sum" dB -11
modulate note velocity "voice sum" dB 0 9
```

## 5. Macros

The first macro, "speed", adds up to 40 Hz to the clock, from a tick every three frames to one every frame, where the notes blur into a buzzing chord. The second, "duty", moves through the three pulse widths as in NES Pulse Lead, from the 50 percent square at -1 to the 12.5 percent at 1. The third, "echo", adds a dotted-eighth echo, nothing at 0.

```calmsynth
insert macro free
rename "free macro1" speed
modulate speed value clock frequency 0 40
insert macro free
rename "free macro1" duty
setting duty macro 2
setting duty range -- "-1 to 1"
modulate duty value pulse frame -0.5 0.5
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -9
set echo1 mix 0
insert macro free
rename "free macro1" echo
setting echo macro 3
modulate echo value echo1 mix 0 0.4
save "patches/lead/Chip Arp CL.calmsynth"
```

## 6. The family

Each changes the map's entries, the chord, and so shows the map as the chord's whole description.

### 6.1. Chip Arp Minor

The third a semitone lower: 0, 3, 7.

```calmsynth
load "patches/lead/Chip Arp CL.calmsynth"
set chord "entry 2 out" 3
save "patches/lead/Chip Arp Minor CL.calmsynth"
```

### 6.2. Chip Arp Seventh

Four notes, the major triad with its minor seventh, 0, 4, 7, 10: the counter counts to 4 and the map gains an entry, its ins moved to the counter's four steps. With four notes the chord's cycle takes longer, so the clock goes up to 25 Hz to keep it from dragging. The intervals' maximum becomes 10, the widest interval.

```calmsynth
load "patches/lead/Chip Arp CL.calmsynth"
setting counter count 4
setting chord entries 4
set chord "entry 2 in" 0.333
set chord "entry 3 in" 0.667
set chord "entry 3 out" 7
set chord "entry 4 in" 1
set chord "entry 4 out" 10
set intervals maximum 10
set clock frequency 25
save "patches/lead/Chip Arp Seventh CL.calmsynth"
```

### 6.3. Chip Octave Bass

Two entries, 0 and 12, make the tracker's octave bass: the note and its octave alternating at the clock, a bass line that sounds busier than one channel should. The intervals' maximum becomes 12. Its clock is slower, 15 Hz, so each note is heard, and the 50 percent square fills the bottom.

```calmsynth
load "patches/lead/Chip Arp CL.calmsynth"
setting counter count 2
setting chord entries 2
set chord "entry 2 in" 1
set chord "entry 2 out" 12
set intervals maximum 12
set clock frequency 15
set pulse frame 0
set "voice sum" dB -10.5
save "patches/bass/Chip Octave Bass CL.calmsynth"
```
