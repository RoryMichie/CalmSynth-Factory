# Feedback FM Bass

An FM operator can modulate its own phase. Fed back a little of its own output, a sine leans: each cycle rises sooner than it falls, and as the feedback grows the wave bends toward a sawtooth, gaining harmonics at the rate a saw has them. That makes feedback the FM synthesizer's filter: turn it down and the tone darkens toward a sine, turn it up and it brightens toward a saw, with no filter in the patch. The DX7's basses lean on it. Here a single operator with an envelope on its feedback makes a bass whose every note starts bright and settles dark, as a filter envelope would, and it is built from the starting patch.

## 1. One operator

Replace the starting oscillator, WT1, with the classic FM kit and set it to one operator. Its index is its level, as it goes to the output; it rests at 0 so that the amplitude envelope can add to it. The envelope rises in 2 milliseconds, falls in half a second to a sustain of 0.8, and releases quickly, as a bass line wants.

```calmsynth
new "Feedback FM Bass.calmsynth"
replace WT1 "classic fm"
rename FM1 "fm bass"
setting "fm bass" operators 1
set "fm bass" "operator 1 index" 0
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "fm bass" "operator 1 index" 0 1
set "amp env" attack 0.002
set "amp env" decay 0.5
set "amp env" sustain 0.8
set "amp env" release 0.06
```

Played now, it is a pure sine bass: a sub with no edge.

## 2. The feedback envelope

The operator's feedback, in radians, is how far its own output pushes its phase. Measured on this patch at C2: at 0.5 the second harmonic is 14 dB under the fundamental and the tenth 76 dB under, nearly a sine; at 1 the tenth is 34 dB under; at 1.6 the second is 7 dB under, the fifth 17, and the tenth 24, close to a saw's 6, 14, and 20. Past 2 the feedback stops settling and the operator turns to noise, so 1.6 is about as far as a clean tone goes.

A second envelope adds to the feedback, up to 1.6 at its peak. Its decay is exponential, 0.6 seconds to fall 60 dB, to a sustain of 0.15: every note starts with a saw's bite and settles within a quarter of a second to a round tone with a little edge.

```calmsynth
insert envelope free
rename "free env1" "feedback env"
modulate "feedback env" level "fm bass" "operator 1 feedback" 0 1
rename mod2 "bite depth"
setting "feedback env" "decay shape" exponential
set "feedback env" attack 0
set "feedback env" decay 0.6
set "feedback env" sustain 0.15
set "feedback env" release 0.06
```

The modulation's maximum is set from 1 in the next step, by the velocity.

## 3. Velocity

A harder note bites harder. The velocity adds to the bite depth's maximum, up to 0.75 more: at a velocity of 0.8 the feedback peaks at 1.6, and at the softest at 1, darker. It adds to the voice sum's dB as well, from -10 at the softest to 0.

```calmsynth
modulate note velocity "bite depth" maximum 0 0.75
modulate note velocity "voice sum" dB -10 0
```

## 4. Playing it as a bass

One note at a time, each starting the envelopes afresh. The voice sum's dB sets the loudness.

```calmsynth
mono retrigger
set "voice sum" dB 3.5
```

## 5. Macros

Two macros: how much bite the note keeps once it has settled (bite, raising the feedback envelope's sustain from 0.15 toward 0.85, so the held tone moves from round to a saw's buzz), and how long the bite takes to settle (settle, up to 1.5 seconds more of the feedback envelope's decay).

```calmsynth
insert macro free
rename "free macro1" bite
modulate bite value "feedback env" sustain 0 0.7
insert macro free
rename "free macro1" settle
setting settle macro 2
modulate settle value "feedback env" decay 0 1.5
save "patches/bass/Feedback FM Bass CL.calmsynth"
```

## 6. The family

Each of these starts from Feedback FM Bass and changes one thing or a few.

### 6.1. Feedback FM Bass Sub

A second operator, sent to the output at half the note's frequency, puts a sine an octave under the bass, for weight on small speakers and large ones. The amplitude envelope adds to its index too, so it follows the note.

```calmsynth
load "patches/bass/Feedback FM Bass CL.calmsynth"
setting "fm bass" operators 2
setting "fm bass" "operator 2 destination" output
set "fm bass" "operator 2 index" 0
set "fm bass" "operator 2 ratio" 0.5
modulate "amp env" level "fm bass" "operator 2 index" 0 0.6
set "voice sum" dB 1.8
save "patches/bass/Feedback FM Bass Sub CL.calmsynth"
```

### 6.2. Feedback FM Bass Pluck

With no sustain on either envelope, the note dies away as its bite does: a plucked, picked bass that leaves room between notes.

```calmsynth
load "patches/bass/Feedback FM Bass CL.calmsynth"
setting "amp env" "decay shape" exponential
set "amp env" decay 0.9
set "amp env" sustain 0
set "feedback env" sustain 0
set "voice sum" dB 9
save "patches/bass/Feedback FM Bass Pluck CL.calmsynth"
```

### 6.3. Feedback FM Bass Grit

Held at the edge, the feedback rests at 0.9 under its envelope and the envelope takes it to the brink of noise: the sustain keeps a saw's buzz and the attack frays.

```calmsynth
load "patches/bass/Feedback FM Bass CL.calmsynth"
set "fm bass" "operator 1 feedback" 0.9
set "bite depth" maximum 0.7
save "patches/bass/Feedback FM Bass Grit CL.calmsynth"
```
