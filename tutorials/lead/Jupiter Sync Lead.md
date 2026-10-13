# Jupiter Sync Lead

Hard sync is two oscillators where one restarts the other: every time the first begins a cycle, the second is thrown back to the start of its own, wherever it was. The note's pitch stays the first oscillator's, but the second's own pitch, set higher, decides what happens inside each cycle, and moving it sweeps a band of harmonics through the note like a resonant filter, only harder and more vocal. The Roland Jupiter-8's lead is that sweep, played by an envelope at the start of every note. This tutorial builds it from a saw straight into the voice sum.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1, with a sustain of 0.85 after a half-second decay, and a release of 0.2 seconds.

```calmsynth
new "Jupiter Sync Lead.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" decay 0.5
set "amp env" sustain 0.85
set "amp env" release 0.2
```

## 2. The synced oscillator

The wavetable oscillator's sync warp is hard sync in one oscillator: the note's own cycle is the first oscillator, and within each cycle the wave is played faster, by a multiple the warp sets, restarting at every cycle's start. At a warp of 0.5 the multiple is 1 and nothing happens; each tenth above doubles it to the power of 0.8, so 0.75 plays the wave four times a cycle and 1 sixteen times.

Insert a wavetable oscillator beside VA1 and take VA1 away. Its table starts as a sine, which sync does little to; write a saw into it by its harmonics, each harmonic's amplitude one over its number, and bring its peak to full scale. Then set the warp mode to sync.

```calmsynth
insert wavetable beside VA1
remove VA1
rename WT1 "osc 2"
table harmonics "osc 2" "1 / h"
table normalize "osc 2"
table rename "osc 2" saw
setting "osc 2" "warp mode" sync
```

## 3. The sweep

A second envelope adds up to 0.35 to the warp: at the start of each note the synced saw plays about seven times a cycle, and as the envelope falls, exponentially, 60 dB in 0.8 seconds, the multiple falls with it towards 1.34, where the sustain of 0.15 holds it. The note opens with a bright, tearing "yeow" and settles to a held tone that still has the sync's edge. The attack of 3 milliseconds keeps the sweep from starting with a click.

```calmsynth
insert envelope free
rename "free env1" "sync env"
modulate "sync env" level "osc 2" warp 0 0.35
rename mod2 "sync sweep"
setting "sync env" "decay shape" exponential
set "sync env" attack 0.003
set "sync env" decay 0.8
set "sync env" sustain 0.15
```

Velocity adds up to 0.15 more to the sweep, so a hard note tears further open.

```calmsynth
modulate note velocity "sync sweep" maximum 0 0.15
```

## 4. The first oscillator, and the filter

A Jupiter sync lead keeps its first oscillator in the mix, under the synced one, to hold the note's pitch steady while the sweep moves above it. A square beside osc 2, at the note's pitch, does that: its fundamental is the note's, steady under the sweep, and its odd harmonics thicken the synced saw's. Then a 24 dB ladder low pass at 4000 Hz takes off the harshest of the sync's top, which a Jupiter's filter would do.

```calmsynth
insert square beside "osc 2"
rename VA1 "osc 1"
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 4000
set filter Q 1
```

## 5. One voice, an echo, and loudness

A lead, played one note at a time, gliding 50 milliseconds between keys held together and starting afresh between keys played apart. An echo after the voice sum, low in the mix.

```calmsynth
mono glide
glide time 0.05
insert echo before master audio
rename echo1 echo
set echo mix 0.12
set echo feedback -8
set echo "high cut" 4000
set "voice sum" dB -5
```

## 6. Macros

Sync adds up to 0.25 to the warp under the whole note, so the held tone sits further into the sync's edge: the knob a Jupiter player rides. Sweep adds up to 0.3 to how far the envelope throws it. Brightness opens the filter by up to 8000 Hz. Echo raises the echo's mix by up to 0.35.

```calmsynth
insert macro free
rename "free macro1" sync
modulate sync value "osc 2" warp 0 0.25
insert macro free
rename "free macro1" sweep
setting sweep macro 2
modulate sweep value "sync sweep" maximum 0 0.3
insert macro free
rename "free macro1" brightness
setting brightness macro 3
modulate brightness value filter cutoff 0 8000
insert macro free
rename "free macro1" "echo amount"
setting "echo amount" macro 4
modulate "echo amount" value echo mix 0 0.35
save "patches/lead/Jupiter Sync Lead CL.calmsynth"
```

## 7. The family

Each of these starts from Jupiter Sync Lead.

### 7.1. Sync Lead Slow Sweep

With the sweep's decay at 3 seconds and its sustain at 0, a held note sings down through every multiple from seven to one, like a vowel closing slowly.

```calmsynth
load "patches/lead/Jupiter Sync Lead CL.calmsynth"
set "sync env" decay 3
set "sync env" sustain 0
save "patches/lead/Sync Lead Slow Sweep CL.calmsynth"
```

### 7.2. Sync Lead Rising

With the sweep reversed, the envelope taking 0.35 away from a warp resting at 0.85, the note starts deep in sync and opens out to the plain saw, then sits there. Its attack is 0.25 seconds, so the change is heard as a rise rather than a click.

```calmsynth
load "patches/lead/Jupiter Sync Lead CL.calmsynth"
set "osc 2" warp 0.85
set "sync sweep" maximum -0.35
set "sync env" attack 0.25
set "sync env" sustain 1
save "patches/lead/Sync Lead Rising CL.calmsynth"
```

### 7.3. Sync Stab Poly

The Jupiter-8 is an eight-voice polyphonic synthesizer, and a sync sweep on chords is the sound of a good deal of eighties pop: with eight voices the lead becomes a brassy stab, every note of a chord tearing open together. Chords are louder than single notes, so the voice sum comes down 5 dB.

```calmsynth
load "patches/lead/Jupiter Sync Lead CL.calmsynth"
voices 8
set "voice sum" dB -10
save "patches/key/Sync Stab Poly CL.calmsynth"
```
