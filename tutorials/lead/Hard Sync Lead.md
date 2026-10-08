# Hard Sync Lead

Hard sync restarts one oscillator, the follower, every time another, the leader, starts its cycle. The note's pitch is the leader's; the follower's own pitch is heard only as a band of harmonics, a ripple in the wave, and sweeping the follower's pitch upward is the tearing, vocal sweep of the Prophet-5's sync leads and the Cars' "Let's Go". Here the sweep is a wavetable: a saw played 1 to 8 times faster than the note and restarted every cycle, across 64 frames. An envelope on the frame plays the sweep at every note.

## 1. A saw in the first frame

The follower is a saw. Written by harmonic formula, `2 / (pi * h)` in sine phase, it is a saw of exactly 1024 harmonics, falling from 1 to -1 with the Gibbs overshoot of 1.18 at its jump.

```calmsynth
new "Hard Sync Lead.calmsynth"
replace VA1 wavetable
table harmonics WT1 "2 / (pi * h)" --phase 0
```

## 2. The sync sweep, by wave formula

A wave formula can read the table as it was before the formula began: `wave(x, 1)` is the first frame at the place `x`. So `wave(x * r, 1)` reads the saw r times through each cycle, and at the cycle's end jumps back to its start: a saw synced at a ratio of r. Written over 64 frames with `r = 2 ^ (3 * z)`, the ratio climbs three octaves evenly, from 1 at the first frame, the saw itself, to 8 at the last. Every frame reads the first frame as it was, so the first frame being rewritten as the formula goes changes nothing.

Where r is not whole, the last part-cycle of the follower is cut short, and the wave no longer averages to nothing: it sits on a DC offset, up to 0.15 here, which would thump when a note starts and stops. For a falling saw cut at a fraction f of its cycle, f being `frac(r)`, the offset is `f * (1 - f) / r`, and the formula subtracts it.

```calmsynth
table wave WT1 "wave(x * 2 ^ (3 * z), 1) - frac(2 ^ (3 * z)) * (1 - frac(2 ^ (3 * z))) / 2 ^ (3 * z)" --frames 1-64
table rename WT1 "Hard Sync Sweep"
table save WT1 "wavetables/Hard Sync Sweep.wav"
table show WT1
```

`table show` gives every frame an RMS near the saw's 0.577 and a DC under a thousandth. The brightness climbs from 4.6 at the saw to 23 at the last frames, as the follower's harmonics move up. A wave formula with a jump in it has harmonics past the 1024th, which fold back a little out of place; the jumps here are the saw's own, read faster, and that folding sits tens of dB down, under the band-limited saw's own harmonics. The oscillator then drops whatever harmonics a note's pitch cannot play without aliasing.

## 3. The amplitude envelope

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.003
set "amp env" decay 0.5
set "amp env" sustain 0.8
set "amp env" release 0.2
```

## 4. The sync envelope

The frame rests at 0.1, a ratio of about 1.2, a saw with a little ripple. An envelope adds up to 0.6, throwing the ratio up to nearly five and sweeping it back down over 0.7 seconds to a sustain of a quarter of its depth: the classic sync lead's tearing front. The note's velocity adds up to 0.25 more, so a harder note tears further. Retriggering on glide fires the sweep on legato notes too.

```calmsynth
set WT1 frame 0.1
insert envelope free
rename "free env1" "sync env"
modulate "sync env" level WT1 frame 0 0.6
rename mod2 "sync depth"
set "sync env" attack 0.002
set "sync env" decay 0.7
set "sync env" sustain 0.25
setting "sync env" "retrigger on glide" on
modulate note velocity "sync depth" maximum 0 0.25
```

## 5. Filter, mono, glide

A sync sweep is harsh at the top; a 12 dB low pass at 5 kHz keeps the tear from fizzing. Mono, with a glide of 50 milliseconds.

```calmsynth
insert "ladder low pass 12 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 5000
mono glide
glide time 0.05
insert echo before master audio
set echo1 mix 0.1
set "voice sum" dB -3
```

## 6. Macros

* sync: raises the ratio where the sweep rests, adding up to 0.6 to the frame, from a saw toward the follower three octaves up.
* sweep time: lengthens the sync envelope's decay by up to 2 seconds.
* brightness: opens the filter by up to 12 kHz.
* echo: brings the echo's mix up by 0.3.

```calmsynth
insert macro free
rename "free macro1" sync
modulate sync value WT1 frame 0 0.6
insert macro free
rename "free macro1" "sweep time"
setting "sweep time" macro 2
modulate "sweep time" value "sync env" decay 0 2
insert macro free
rename "free macro1" brightness
setting brightness macro 3
modulate brightness value filter cutoff 0 12000
insert macro free
rename "free macro1" echo
setting echo macro 4
modulate echo value echo1 mix 0 0.3
save "patches/lead/Hard Sync Lead CL.calmsynth"
```

## 7. The family

### 7.1. Hard Sync Wide Lead

Five copies, a fifth of a semitone apart at the outermost, spread across the sides: the same tear, wide enough for a chorus of a track.

```calmsynth
load "patches/lead/Hard Sync Lead CL.calmsynth"
setting WT1 unison 5
set WT1 detune 0.2
set "voice sum" dB -3
save "patches/lead/Hard Sync Wide Lead CL.calmsynth"
```

### 7.2. Hard Sync Pluck

Polyphonic, with the amplitude falling to nothing in under a second and the sweep falling with it, so each note is a short tearing pluck.

```calmsynth
load "patches/lead/Hard Sync Lead CL.calmsynth"
voices 16
setting "amp env" "decay shape" exponential
set "amp env" decay 0.9
set "amp env" sustain 0
set "sync env" decay 0.3
set "sync env" sustain 0
set "voice sum" dB 3
save "patches/pluck/Hard Sync Pluck CL.calmsynth"
```

### 7.3. Hard Sync Swell Lead

The sync envelope rises over a second rather than falling, so a held note opens up through the sync sweep as it sustains: a lead that grows into a scream.

```calmsynth
load "patches/lead/Hard Sync Lead CL.calmsynth"
set "sync env" attack 1.2
set "sync env" decay 1
set "sync env" sustain 0.8
save "patches/lead/Hard Sync Swell Lead CL.calmsynth"
```
