# Trance Gate Pad

The trance gate chops a held pad into sixteenths, the stuttering chords under every trance breakdown. A gate is a rhythm of open and shut, and how long it stays open in each sixteenth is half of its character. The idea here is the comparator: it opens while one signal is at or above another, so comparing a threshold with a ramp that runs through each sixteenth makes a gate whose length is the threshold. Then a sample and hold moves the threshold to a new place at every bar, so the chop tightens and loosens by itself as the pad plays.

## 1. The pad

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Three saws a little apart: the starting saw, and two more beside it, one 12 cents flat and one 12 cents sharp, so the three beat slowly against each other. A ladder low pass at 12 dB an octave and 2500 Hz takes the edge off.

```calmsynth
new "Trance Gate Pad.calmsynth"
replace WT1 saw
insert saw beside VA1
insert saw beside VA1
set VA1 pitch -0.12
set VA3 pitch 0.12
insert "ladder low pass 12 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 2500
set filter Q 0.8
```

## 2. The ramp and the comparator

A saw LFO, inserted free, rises from -1 to 1 once a cycle with no smoothing at its jump; at 8 Hz, tempo synced, a cycle is a sixteenth, and it restarts with each note. The comparator's out is 1 while its a is at or above its b. With the ramp at b and a threshold at a, the gate is open from the start of each sixteenth while the ramp is still below the threshold, and shut from where the ramp passes it to the end. A threshold of 0, halfway up the ramp, opens the gate for the first half of each sixteenth; -0.5 for a quarter of it, 0.5 for three quarters. The comparator's hysteresis, 0.05, keeps it from chattering at the crossing.

```calmsynth
insert saw free
rename "free VA1" ramp
set ramp frequency 8
setting ramp "tempo sync" on
setting ramp retrigger "every note"
insert comparator free
rename "free compare1" chopper
connect ramp audio chopper b
set chopper a 0
```

## 3. The gate on the pad

The comparator's out gates an envelope on the voice sum's amplitude, with a 3 ms attack and a 30 ms release, and a sustain of 1, so each open stretch is the pad at full and each shut one is silence, with the edges rounded just enough not to click.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
connect chopper out "amp env" gate
set "amp env" attack 0.003
set "amp env" decay 0.1
set "amp env" sustain 1
set "amp env" release 0.03
```

## 4. A new gate length every bar

A sample and hold, tempo synced at 0.5 Hz, draws a new random value once a bar, two seconds at 120, and holds it. Modulated onto a constant from -0.5 to 0.5, it moves the threshold a quarter of the ramp either way: in one bar the gate is open for a quarter of each sixteenth, staccato; in the next for nearly three quarters, almost legato. The constant goes straight into the comparator's a, adding to its rest of 0. The modulation is renamed variation, to be reached by a macro.

```calmsynth
insert "sample and hold" free
rename "free S&H1" "bar random"
set "bar random" frequency 0.5
setting "bar random" "tempo sync" on
setting "bar random" retrigger "every note"
insert constant free
rename "free const1" "gate length"
set "gate length" value 0
modulate "bar random" audio "gate length" value -0.5 0.5
rename mod2 variation
connect "gate length" out chopper a
```

## 5. Echo and level

An echo of a dotted eighth fills the gaps a little with the pad's own repeats, crossing them to the other side, as trance gates nearly always are. Nine saws in a three-note chord are loud, so the voice sum comes down 8 dB.

```calmsynth
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -8
set echo1 mix 0.15
set echo1 cross 0.6
set echo1 "high cut" 5000
set "voice sum" dB -8
```

## 6. Macros

Open adds to the threshold, up to a whole ramp's half: at the top the gate barely shuts and the pad nearly holds. A comparator's inputs take what is connected as it is, so the macro is connected and not modulated, adding its value of 0 to 1. Steady narrows the variation from bar to bar until, at the top, every bar is gated alike. Cutoff opens the filter. Echo raises the echo's mix and feedback.

```calmsynth
insert macro free
rename "free macro1" open
connect open value chopper a
insert macro free
rename "free macro1" steady
setting steady macro 2
modulate steady value variation minimum 0 0.5
modulate steady value variation maximum 0 -0.5
insert macro free
rename "free macro1" cutoff
setting cutoff macro 3
modulate cutoff value filter cutoff 0 6000
insert macro free
rename "free macro1" echo
setting echo macro 4
modulate echo value echo1 mix 0 0.3
modulate echo value echo1 feedback 0 4
save "patches/pad/Trance Gate Pad CL.calmsynth"
```

## 7. The family

### 7.1. Trance Gate Pad Eighths

The ramp at 4 Hz chops in eighths: a slower, broader pulse for a breakdown's first bars.

```calmsynth
load "patches/pad/Trance Gate Pad CL.calmsynth"
set ramp frequency 4
save "patches/pad/Trance Gate Pad Eighths CL.calmsynth"
```

### 7.2. Trance Gate Pad Triplet

The ramp at 12 Hz chops in sixteenth-note triplets, six to the beat, a rolling gate that pulls against a straight hat.

```calmsynth
load "patches/pad/Trance Gate Pad CL.calmsynth"
set ramp frequency 12
save "patches/pad/Trance Gate Pad Triplet CL.calmsynth"
```

### 7.3. Trance Gate Pad Dark

The filter down to 800 Hz with a Q of 1: the gated chord as a muffled throb under a mix, the way a gate is often brought in before the filter opens. With the voice sum where the main patch has it, this one measured about 1 dB louder and peaked at the limit, so the voice sum comes down a further 1 dB.

```calmsynth
load "patches/pad/Trance Gate Pad CL.calmsynth"
set filter cutoff 800
set filter Q 1
set "voice sum" dB -9
save "patches/pad/Trance Gate Pad Dark CL.calmsynth"
```
