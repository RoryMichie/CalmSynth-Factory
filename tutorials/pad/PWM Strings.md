# PWM Strings

Pulse-width modulation is the sound of the string machines and of the Juno's pads: a pulse wave whose width is swept slowly by an LFO, so its harmonics come and go in a slow shimmer, as if several oscillators were beating against one another. Here the sweep is a wavetable: 64 frames, each a pulse a little narrower than the last, written by one harmonic formula. An LFO on the frame input plays the sweep, and a chorus after the voice sum does the rest.

## 1. A wavetable oscillator

```calmsynth
new "PWM Strings.calmsynth"
replace VA1 wavetable
```

## 2. The pulse, by harmonic formula

A pulse that is high for a share w of its cycle has harmonics of amplitude `4 / (pi * h) * sin(pi * h * w)`, in cosine phase, a phase of 0.25. At w of 0.5 the sine is 1 at the odd harmonics and 0 at the even ones, and the pulse is a square. As w narrows, the even harmonics come in and the zeros of `sin(pi * h * w)` move down the spectrum: at w of 0.1 every tenth harmonic is missing. That moving comb of gaps is what is heard as the shimmer.

Over many frames, `z` says how far through them each frame is, 0 at the first and 1 at the last. So `w = 0.5 - 0.4 * z` takes the width from a square at frame 1 to a tenth at frame 64.

A narrow pulse has less power than a square: its RMS is `2 * sqrt(w * (1 - w))`, 1 for the square and 0.6 at a tenth, 4.4 dB quieter. Dividing by it holds every frame at one power, so the sweep is heard as colour and does not pump. Written out, with w in place:

```calmsynth
table harmonics WT1 "4 / (pi * h) * sin(pi * h * (0.5 - 0.4 * z)) / (2 * sqrt((0.5 - 0.4 * z) * (0.5 + 0.4 * z)))" --phase 0.25 --frames 1-64
table rename WT1 "PWM Sweep"
table save WT1 "wavetables/PWM Sweep.wav"
table show WT1
```

`table show` gives every frame an RMS of 1. The brightness, the mean harmonic by power, climbs from 3.3 at the square to 7.9 at the tenth, and the peak from 1.18 to 3.1, as the narrow pulse gathers its power into a spike.

## 3. The pad's envelope and filter

A string machine swells in and lets go slowly. The envelope multiplies the voice sum's amplitude from 0 to 1, with an attack of half a second and a release of 1.2 seconds. A low pass at 3.5 kHz takes the edge off the narrow pulses, whose harmonics would otherwise fizz.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.5
set "amp env" decay 1
set "amp env" sustain 1
set "amp env" release 1.2
insert "ladder low pass 12 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 3500
```

## 4. The width LFO

A triangle inserted free is an LFO for all voices, at 2 Hz until set. At 0.35 Hz it sweeps the frame from 0, the square, up to 0.6, a pulse about a quarter wide, and back every three seconds. A triangle's sweep is even, so it lingers nowhere. Two copies in the oscillator, a fifth of a semitone apart, add the slow beating of two oscillators.

```calmsynth
insert triangle free
rename "free VA1" "width lfo"
set "width lfo" frequency 0.35
modulate "width lfo" audio WT1 frame 0 0.6
rename mod2 "pwm depth"
setting WT1 unison 2
set WT1 detune 0.2
```

## 5. Chorus and room

The Juno's chorus is two delays a few milliseconds long, swept by slow LFOs. CalmSynth's chorus does this after the voice sum; at its rests it is the classic setting. A reverb with a mix of 0.12 gives the pad a room without washing it.

```calmsynth
insert chorus before master audio
insert reverb before master audio
set reverb1 mix 0.12
set "voice sum" dB -7
```

## 6. Macros

* width: narrows the pulse at the LFO's low point, adding up to 0.4 to the frame's rest, so the sweep runs from about a third wide to a tenth: thinner and nasal.
* motion: speeds the LFO, adding up to 4 Hz, from a slow shimmer to a fast warble.
* brightness: opens the filter by up to 8 kHz.
* space: brings the reverb's mix up by 0.25.

The width macro's modulation is renamed "width reach", so a variation can shorten it.

```calmsynth
insert macro free
rename "free macro1" width
modulate width value WT1 frame 0 0.4
rename mod2 "width reach"
insert macro free
rename "free macro1" motion
setting motion macro 2
modulate motion value "width lfo" frequency 0 4
insert macro free
rename "free macro1" brightness
setting brightness macro 3
modulate brightness value filter cutoff 0 8000
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
save "patches/pad/PWM Strings CL.calmsynth"
```

## 7. The family

### 7.1. PWM Brass

An envelope takes the place of the LFO: each note starts on the square and the envelope narrows the pulse over a quarter second, while a second envelope opens the filter, so the note blares at its front as brass does. A shorter attack and release make it playable as stabs.

```calmsynth
load "patches/pad/PWM Strings CL.calmsynth"
set "pwm depth" maximum 0
set "amp env" attack 0.04
set "amp env" sustain 0.8
set "amp env" release 0.3
insert envelope free
rename "free env1" "width env"
modulate "width env" level WT1 frame 0 0.7
set "width env" attack 0.25
set "width env" decay 0.6
set "width env" sustain 0.3
set filter cutoff 1200
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 4000
set "filter env" attack 0.08
set "filter env" decay 0.5
set "filter env" sustain 0.4
set "voice sum" dB -6
save "patches/pad/PWM Brass CL.calmsynth"
```

### 7.2. PWM Strings Slow

The LFO slowed to one sweep in eight seconds and the attack to two, for a backdrop that hardly seems to move but never stands still.

```calmsynth
load "patches/pad/PWM Strings CL.calmsynth"
set "width lfo" frequency 0.125
set "amp env" attack 2
set "amp env" release 2.5
save "patches/pad/PWM Strings Slow CL.calmsynth"
```

### 7.3. PWM Pulse Keys

The pad made a key: no attack, an exponential decay falling 60 dB in three seconds, and a short release, with the LFO faster at 1.5 Hz so each struck chord shimmers as it dies. A struck chord of narrow pulses peaks high, as their power gathers into spikes that line up at the onset, so the sweep and the width macro reach less far: the pulse narrows no further than about a fifth.

```calmsynth
load "patches/pad/PWM Strings CL.calmsynth"
set "amp env" attack 0.003
setting "amp env" "decay shape" exponential
set "amp env" decay 3
set "amp env" sustain 0
set "amp env" release 0.3
set "width lfo" frequency 1.5
set "pwm depth" maximum 0.45
set "width reach" maximum 0.15
set "voice sum" dB 0
save "patches/key/PWM Pulse Keys CL.calmsynth"
```
