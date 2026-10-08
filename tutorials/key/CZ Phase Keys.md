# CZ Phase Keys

Casio's CZ synthesizers had no filter. They read a cosine through a bent phase: where the phase runs fast for part of the cycle and slow for the rest, the cosine is squeezed into a steep edge and stretched into a slow ramp, and the wave becomes saw-like. How far the phase is bent was the DCW, the digitally controlled wave, and an envelope on it did a filter envelope's work. This tutorial writes the CZ's saw as a wavetable by wave formula, 64 frames from a pure cosine to the most bent, and plays it as an electric-piano-like key whose brightness falls with each note.

## 1. A wavetable oscillator

```calmsynth
new "CZ Phase Keys.calmsynth"
replace VA1 wavetable
```

## 2. Phase distortion, by wave formula

A wave formula gives each sample of a frame from `x`, its place in the cycle from 0 up to 1. A cosine is `cos(tau * x)`. Phase distortion puts a bent phase in place of `x`: for a knee d, the phase runs from 0 to a half while `x` runs from 0 to d, and from a half to 1 while `x` runs from d to 1:

    phase = x * 0.5 / d                          where x < d
    phase = 0.5 + 0.5 * (x - d) / (1 - d)        otherwise

At d of a half the phase is `x` itself and the wave is a cosine. As d shrinks, the cosine falls from 1 to -1 within the first d of the cycle and climbs back slowly over the rest: a saw with rounded corners. The steep fall lasts about d of a cycle, so the wave has harmonics up to about one over 2d. For the sweep across the frames to brighten evenly, octave by octave, d shrinks by a constant ratio each frame rather than a constant step: `d = 0.5 * 0.02 ^ z` runs from 0.5 at the first frame to 0.01 at the last, as `z` runs from 0 to 1. With d in place, `0.5 * x / d` is `x / 0.02 ^ z`:

```calmsynth
table wave WT1 "cos(tau * if(x < 0.5 * 0.02 ^ z, x / 0.02 ^ z, 0.5 + 0.5 * (x - 0.5 * 0.02 ^ z) / (1 - 0.5 * 0.02 ^ z)))" --frames 1-64
table rename WT1 "CZ Phase Saw"
table save WT1 "wavetables/CZ Phase Saw.wav"
table show WT1
```

`table show` gives every frame the same RMS, 0.707, and the same peak, 1: bending the phase only moves the cosine's samples about in time, so the wave's power and its peak never change. That is phase distortion's gift, and why the CZ needed no level correction as the DCW moved. The brightness climbs evenly from 1, the cosine, to 2.2 at the last frame, where about 120 harmonics are within 60 dB of the loudest. The CZ's saw is not as bright as an analog saw (4.6): its harmonics fall away faster above one over 2d.

## 3. The DCW envelope

The frame rests at 0, the cosine. An envelope adds up to 0.55 to it, falling from its peak toward a sustain of 0.15 with an exponential decay of 1.5 seconds, so each note starts bright and mellows, as an electric piano does. The modulation is renamed "dcw depth" for the macros and the velocity below.

```calmsynth
insert envelope free
rename "free env1" "dcw env"
modulate "dcw env" level WT1 frame 0 0.55
rename mod1 "dcw depth"
setting "dcw env" "decay shape" exponential
set "dcw env" attack 0.002
set "dcw env" decay 1.5
set "dcw env" sustain 0.15
set "dcw env" release 0.5
```

## 4. Velocity

The CZ let velocity set how far the DCW opened. The note's velocity, from 0 to 1, adds up to 0.3 more to the depth, so a hard note reaches 0.85 of the way to the brightest frame and a soft one stays near the cosine.

```calmsynth
modulate note velocity "dcw depth" maximum 0 0.3
```

## 5. The amplitude envelope, and two lines

A key's level dies away whether held or not: an exponential decay of 4 seconds to a sustain of 0, and a release of 0.4 seconds. The CZ could play two lines together, slightly detuned, for its thicker sounds; two copies in the oscillator, 0.12 semitones apart, do the same.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" "decay shape" exponential
set "amp env" attack 0.002
set "amp env" decay 4
set "amp env" sustain 0
set "amp env" release 0.4
setting WT1 unison 2
set WT1 detune 0.12
```

## 6. Chorus and room

The CZ was often heard through a chorus. A chorus mixed in at 0.35 and a short reverb at 0.1 finish it.

```calmsynth
insert chorus before master audio
set chorus1 mix 0.35
insert reverb before master audio
set reverb1 decay 1.8
set reverb1 mix 0.1
set "voice sum" dB 0.5
```

## 7. Macros

* dcw: opens the DCW further, adding up to 0.45 to its depth, toward the most bent frame.
* decay: lengthens the DCW's decay by up to 4 seconds, so the brightness lingers.
* detune: widens the two lines' detune by up to 0.3 semitones, from a thickening to a sour chorus.
* space: brings the reverb's mix up by 0.25.

```calmsynth
insert macro free
rename "free macro1" dcw
modulate dcw value "dcw depth" maximum 0 0.45
insert macro free
rename "free macro1" decay
setting decay macro 2
modulate decay value "dcw env" decay 0 4
insert macro free
rename "free macro1" detune
setting detune macro 3
modulate detune value WT1 detune 0 0.3
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
save "patches/key/CZ Phase Keys CL.calmsynth"
```

## 8. The family

### 8.1. CZ Phase Brass

The DCW opens slowly, over a fifth of a second, and holds at half its depth while the key is held, and the amplitude sustains: a brass section's swell and blare, the CZ's most famous use.

```calmsynth
load "patches/key/CZ Phase Keys CL.calmsynth"
set "dcw env" attack 0.18
set "dcw env" decay 0.8
set "dcw env" sustain 0.5
set "amp env" attack 0.03
set "amp env" sustain 0.85
set "amp env" release 0.3
set "voice sum" dB -5
save "patches/pad/CZ Phase Brass CL.calmsynth"
```

### 8.2. CZ Phase Pluck

The DCW and the amplitude both fall in a fraction of a second, with no sustain: a short, woody pluck whose brightness is gone before the note is.

```calmsynth
load "patches/key/CZ Phase Keys CL.calmsynth"
set "dcw env" decay 0.25
set "dcw env" sustain 0
set "amp env" decay 0.6
set "amp env" release 0.15
set "voice sum" dB 9
save "patches/pluck/CZ Phase Pluck CL.calmsynth"
```

### 8.3. CZ Phase Bells

The two lines an octave and a fifth apart in place of a slight detune is a CZ trick for bells: here the oscillator's two copies are spread 9.5 semitones either side of a pitch raised by 9.5, so one plays the note and the other an octave and a fifth above it, 19 semitones up. The DCW falls more slowly. The detune macro now pulls the upper line sharp of the fifth, toward a bell's out-of-tune partials.

```calmsynth
load "patches/key/CZ Phase Keys CL.calmsynth"
set WT1 pitch 9.5
set WT1 detune 9.5
set "dcw env" decay 3
set "voice sum" dB -1
save "patches/key/CZ Phase Bells CL.calmsynth"
```
