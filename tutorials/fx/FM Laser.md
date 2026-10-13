# FM Laser

The laser of every space game is a tone whose pitch falls several octaves in a tenth of a second. A plain oscillator does it, but FM does it better: the same envelope that drops the pitch also drops the modulation index, so the note starts as a bright, buzzing smear and falls into a plain tone. Here it is built on the classic FM kit, with a single envelope doing both jobs.

## 1. A two-operator kit and its amplitude

Replace the starting oscillator, WT1, with the classic FM kit. A new kit is two operators in a stack: operator 2 feeds the phase of operator 1, which is heard. An envelope on the voice sum's amplitude, one-shot so the laser plays out however short the key, rises in a millisecond and falls in 0.35 seconds, a straight line in amplitude that ends cleanly at nothing.

```calmsynth
new "FM Laser.calmsynth"
replace WT1 "classic fm"
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" mode one-shot
set "amp env" attack 0.001
set "amp env" decay 0.35
set "amp env" sustain 0
```

## 2. The zap envelope

A second envelope, one-shot, with no attack and an exponential decay of 0.4 seconds, adds 0 to 36 semitones to the kit's pitch. Played at C4, the laser starts at C7, 2093 Hz, and falls through 629 Hz at 50 milliseconds and 279 Hz at 200 to the note. An exponential envelope in semitones is a fall that slows as it goes, so the ear hears a fast swoop and a short settling tail. Rename the modulation "zap depth", since a macro moves it.

```calmsynth
insert envelope free
rename "free env1" "zap env"
setting "zap env" mode one-shot
setting "zap env" "decay shape" exponential
set "zap env" attack 0
set "zap env" decay 0.4
set "zap env" sustain 0
modulate "zap env" level FM1 pitch 0 36
rename mod2 "zap depth"
```

## 3. The index falls with the pitch

Operator 2 at a ratio of 1.5 puts its sidebands between the harmonics, so the start of the laser is metallic rather than a plain bright tone. Its index rests at 1 and the zap envelope adds up to 4 more: five radians of deviation at the top, a dense spray of sidebands, falling to one radian, two or three sidebands each side, as the pitch lands. A little feedback on operator 2, 0.6 radians, turns its sine toward a saw, which roughens the spray.

```calmsynth
set FM1 "operator 2 ratio" 1.5
set FM1 "operator 2 index" 1
modulate "zap env" level FM1 "operator 2 index" 0 4
set FM1 "operator 2 feedback" 0.6
```

## 4. An echo

An echo after the voice sum, ping-ponging from side to side at a dotted eighth (0.375 seconds at 120, synced to the host's tempo), losing 8 dB a repeat, with a mix of 0.15: a laser in a space.

```calmsynth
insert echo before master audio
rename echo1 echoes
setting echoes "tempo sync" on
set echoes time 0.375
set echoes feedback -8
set echoes cross 1
set echoes mix 0.15
set "voice sum" dB 2
```

## 5. Macros

Zap adds up to 24 semitones to how far the pitch falls, from a laser to a long descending whistle. Grit adds up to 2.5 radians to operator 2's feedback, from a metallic zap to a noisy one. Echo amount adds up to 0.35 to the echo's mix.

```calmsynth
insert macro free
rename "free macro1" zap
modulate zap value "zap depth" maximum 0 24
insert macro free
rename "free macro1" grit
setting grit macro 2
modulate grit value FM1 "operator 2 feedback" 0 2.5
insert macro free
rename "free macro1" "echo amount"
setting "echo amount" macro 3
modulate "echo amount" value echoes mix 0 0.35
save "patches/fx/FM Laser CL.calmsynth"
```

## 6. The family

Each of these starts from FM Laser and changes one thing or a few.

### 6.1. Electric Zap

The zap falls four octaves in a fifth of the time, with the index higher and the feedback near noise: a spark rather than a shot. Over so short a fall, more depth is hardly heard, so the zap macro is made again on the decays of both envelopes, stretching the spark back toward a laser.

```calmsynth
load "patches/fx/FM Laser CL.calmsynth"
set "zap env" decay 0.08
set "amp env" decay 0.15
set "zap depth" maximum 48
set FM1 "operator 2 index" 3
set FM1 "operator 2 feedback" 1.5
remove zap
insert macro free
rename "free macro1" zap
modulate zap value "zap env" decay 0 0.3
modulate zap value "amp env" decay 0 0.2
set "voice sum" dB 3
save "patches/fx/Electric Zap CL.calmsynth"
```

### 6.2. Laser Burst

Both envelopes looping, synced, with decays of 0.125 seconds: while the key is held, the laser fires every sixteenth note at the host's tempo, a burst from a blaster. A looping envelope attacks again from where it is at the end of its decay, so the amplitude's attack is lengthened to 5 milliseconds to keep each shot from clicking in.

```calmsynth
load "patches/fx/FM Laser CL.calmsynth"
setting "amp env" mode looping
setting "amp env" "tempo sync" on
set "amp env" attack 0.005
set "amp env" decay 0.12
set "amp env" release 0.05
setting "zap env" mode looping
setting "zap env" "tempo sync" on
set "zap env" decay 0.125
set "voice sum" dB 0
save "patches/fx/Laser Burst CL.calmsynth"
```

### 6.3. Rising Laser

The zap depth made negative, from 0 to -36 semitones, and the kit's pitch raised 36: the laser now starts on the note and climbs three octaves, the power-up rather than the shot. The zap macro now shortens the climb, as it adds to a maximum below 0.

```calmsynth
load "patches/fx/FM Laser CL.calmsynth"
set FM1 pitch 36
set "zap depth" maximum -36
set "voice sum" dB 0
save "patches/fx/Rising Laser CL.calmsynth"
```
