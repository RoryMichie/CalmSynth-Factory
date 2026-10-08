# CZ Reso Pluck

The CZ synthesizers faked a resonant filter without one. They played a cosine many times faster than the note, restarted it at the start of every cycle, and faded it out across the cycle under a falling ramp, a window. The cosine's speed is where the resonance sits, and the restart every cycle makes it a harmonic of the note. Sweeping the speed sounds like sweeping a resonant filter's cutoff, but thinner and glassier. This tutorial writes that wave as a 64-frame wavetable, the resonance climbing four octaves across it, and plays it as a pluck that sweeps down with every note.

## 1. A wavetable oscillator

```calmsynth
new "CZ Reso Pluck.calmsynth"
replace VA1 wavetable
```

## 2. The windowed cosine, by wave formula

In a wave formula `x` runs from 0 up to 1 through the cycle. `cos(tau * m * x)` is a cosine m times faster than the note, starting afresh at every cycle. `(1 - x)` is the window, falling from 1 to nothing across the cycle, so the fast cosine fades out and is restarted at full level, a jump the ear hears as the note's own pitch. For the resonance to climb evenly in octaves across the frames, m is `2 ^ (4 * z)`: 1 at the first frame, 16 at the last.

A wave written this way sits off the middle: its mean across the cycle, its DC, is `(1 - cos(tau * m)) / (tau * m) ^ 2`, which is nothing where m is whole and up to a few hundredths between. A harmonic formula never touches DC, so the wave formula takes it away itself, by subtracting it:

```calmsynth
table wave WT1 "(1 - x) * cos(tau * 2 ^ (4 * z) * x) - (1 - cos(tau * 2 ^ (4 * z))) / (tau * 2 ^ (4 * z)) ^ 2" --frames 1-64
table rename WT1 "CZ Resonance"
table save WT1 "wavetables/CZ Resonance.wav"
table show WT1
```

`table show` gives every frame a peak of 1 and an RMS of about 0.41, with DC a few ten-thousandths, the samples' rounding of the jump. The brightness climbs from 3 at the first frame to 17 at the last, where the loudest harmonics are around the 16th. `table show WT1 40` shows one frame's harmonics: at frame 40, m is about 10.5, and the 5th and 6th harmonics are loudest, the resonance falling between them, with the rest falling away either side. The fundamental is far quieter than the resonance in the upper frames, as in a resonant filter turned up high: this is a thin, bright sound by nature.

## 3. The amplitude envelope

A pluck: no attack, an exponential decay of 1.2 seconds to nothing, and a short release.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" "decay shape" exponential
set "amp env" attack 0.001
set "amp env" decay 1.2
set "amp env" sustain 0
set "amp env" release 0.2
```

## 4. The resonance envelope

The frame rests at 0.1, a low resonance near the second harmonic. An envelope adds up to 0.6 to it and falls back with an exponential decay of 0.5 seconds, so every note starts with the resonance high and sweeps it down, the CZ's version of the resonant filter pluck. The note's velocity adds up to 0.3 more, so a hard note sweeps from higher.

```calmsynth
set WT1 frame 0.1
insert envelope free
rename "free env1" "reso env"
modulate "reso env" level WT1 frame 0 0.6
rename mod2 "reso depth"
setting "reso env" "decay shape" exponential
set "reso env" attack 0.001
set "reso env" decay 0.5
set "reso env" sustain 0
modulate note velocity "reso depth" maximum 0 0.3
```

## 5. Echo and room

A pluck wants its echoes. A dotted-eighth echo at 120 beats a minute, 0.375 seconds, its rest, mixed in at 0.15, and a short reverb.

```calmsynth
insert echo before master audio
set echo1 mix 0.15
insert reverb before master audio
set reverb1 decay 1.5
set reverb1 mix 0.1
set "voice sum" dB 7.5
```

## 6. Macros

* resonance: raises where the resonance rests, adding up to 0.6 to the frame, so the sweep ends higher and the pluck stays bright.
* decay: lengthens the resonance's fall by up to 1.5 seconds.
* echo: brings the echo's mix up by 0.3.
* space: brings the reverb's mix up by 0.25.

```calmsynth
insert macro free
rename "free macro1" resonance
modulate resonance value WT1 frame 0 0.6
insert macro free
rename "free macro1" decay
setting decay macro 2
modulate decay value "reso env" decay 0 1.5
insert macro free
rename "free macro1" echo
setting echo macro 3
modulate echo value echo1 mix 0 0.3
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
save "patches/pluck/CZ Reso Pluck CL.calmsynth"
```

## 7. The family

### 7.1. CZ Reso Sweep Pad

The envelope is slowed into a swell, and a slow triangle LFO sweeps the resonance up and down while a chord is held, with two copies detuned for width.

```calmsynth
load "patches/pluck/CZ Reso Pluck CL.calmsynth"
set "amp env" attack 0.8
set "amp env" sustain 1
set "amp env" release 1.5
set "reso depth" maximum 0
insert triangle free
rename "free VA1" sweep
set sweep frequency 0.1
modulate sweep audio WT1 frame 0 0.5
setting WT1 unison 2
set WT1 detune 0.1
set "voice sum" dB -3.5
save "patches/pad/CZ Reso Sweep Pad CL.calmsynth"
```

### 7.2. CZ Reso Lead

Mono, gliding, the resonance held up while the key is down: the envelope rises over a tenth of a second and sustains at half its depth.

```calmsynth
load "patches/pluck/CZ Reso Pluck CL.calmsynth"
mono glide
glide time 0.05
set "amp env" sustain 0.8
set "amp env" release 0.2
set "reso env" attack 0.1
set "reso env" decay 0.6
set "reso env" sustain 0.5
set "voice sum" dB 2.5
save "patches/lead/CZ Reso Lead CL.calmsynth"
```

### 7.3. CZ Reso Blip

The resonance falls 60 dB in 0.08 seconds, so it is gone within a few hundredths, and the note in 0.8: a short, zapping blip for a sequenced line.

```calmsynth
load "patches/pluck/CZ Reso Pluck CL.calmsynth"
set "reso env" decay 0.08
set "amp env" decay 0.8
set "voice sum" dB 9
save "patches/pluck/CZ Reso Blip CL.calmsynth"
```
