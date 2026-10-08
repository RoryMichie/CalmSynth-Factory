# Hollow Octave Pluck

A saw is its odd harmonics and its even ones together. The odd ones alone are a square, hollow and woody, a clarinet's colour. The even ones alone are the saw an octave up, since every even harmonic of a note is a harmonic of its octave. A table that crossfades between the two, through the saw, is one gesture from hollow to full to octave. This tutorial writes it with one harmonic formula and plays it as a pluck that rings an octave up at its front and settles into a hollow tone.

## 1. A wavetable oscillator

```calmsynth
new "Hollow Octave Pluck.calmsynth"
replace VA1 wavetable
```

## 2. The odd-to-even morph, by harmonic formula

Start from the saw, `2 / (pi * h)`, and weigh its odd harmonics by one number and its even ones by another. Over 32 frames, with `z` from 0 at the first to 1 at the last, the odd weight is `cos(pi / 2 * z)` and the even weight `sin(pi / 2 * z)`, an equal-power crossfade: at the first frame the odd harmonics alone, at the middle both at 0.707, which is the saw itself with a level of 0.707, and at the last the even ones alone.

The odd harmonics carry three quarters of a saw's power and the even ones a quarter, so the crossfade alone would fall 6 dB from the hollow end to the octave end. Dividing by the square root of `0.75 * odd weight ^ 2 + 0.25 * even weight ^ 2` holds every frame at the saw's power, an RMS of 0.577:

```calmsynth
table harmonics WT1 "if(h % 2 == 1, cos(pi / 2 * z), sin(pi / 2 * z)) * 2 / (pi * h) / sqrt(0.75 * cos(pi / 2 * z) ^ 2 + 0.25 * sin(pi / 2 * z) ^ 2)" --phase 0 --frames 1-32
table rename WT1 "Odd Even Morph"
table save WT1 "wavetables/Odd Even Morph.wav"
table show WT1
```

`table show` gives every frame an RMS of 0.577. The odd share, the share of the power in odd harmonics, runs from 1 at the first frame through 0.73 at frame 17, near the saw's 0.75, to 0 at the last; the brightness from 3.3, the square's, to 8.3, twice the saw's 4.6 less a little, as the octave's harmonics are counted from the note.

## 3. The pluck

An envelope multiplies the voice sum's amplitude: no attack, an exponential decay of 1.4 seconds to nothing.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" "decay shape" exponential
set "amp env" attack 0.001
set "amp env" decay 1.4
set "amp env" sustain 0
set "amp env" release 0.25
```

## 4. From the octave to the hollow

The frame rests at 0, the odd harmonics alone. A second envelope adds up to 0.75 to it and falls with an exponential decay of 0.6 seconds, so each note strikes near the octave end, a ringing octave-and-note, passes through the saw, and settles hollow. The note's velocity adds up to 0.25 more, so a hard note starts on the octave alone. That modulation is renamed "velocity reach" so a variation can turn it round.

```calmsynth
insert envelope free
rename "free env1" "morph env"
modulate "morph env" level WT1 frame 0 0.75
rename mod2 "morph depth"
setting "morph env" "decay shape" exponential
set "morph env" attack 0.001
set "morph env" decay 0.6
set "morph env" sustain 0
modulate note velocity "morph depth" maximum 0 0.25
rename mod2 "velocity reach"
```

## 5. Softening and echo

A 12 dB low pass at 4 kHz rounds the top, and an echo mixed at 0.15 and a short reverb give the pluck room.

```calmsynth
insert "ladder low pass 12 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 4000
insert echo before master audio
set echo1 mix 0.15
insert reverb before master audio
set reverb1 decay 1.5
set reverb1 mix 0.1
set "voice sum" dB 5
```

## 6. Macros

* fullness: raises where the morph settles, adding up to 0.5 to the frame, from hollow to the full saw.
* ring: lengthens the morph's fall by up to 2 seconds, so the octave rings on.
* brightness: opens the filter by up to 10 kHz.
* echo: brings the echo's mix up by 0.3.

The fullness macro's modulation is renamed "fullness reach", for the same reason.

```calmsynth
insert macro free
rename "free macro1" fullness
modulate fullness value WT1 frame 0 0.5
rename mod2 "fullness reach"
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value "morph env" decay 0 2
insert macro free
rename "free macro1" brightness
setting brightness macro 3
modulate brightness value filter cutoff 0 10000
insert macro free
rename "free macro1" echo
setting echo macro 4
modulate echo value echo1 mix 0 0.3
save "patches/pluck/Hollow Octave Pluck CL.calmsynth"
```

## 7. The family

### 7.1. Hollow Octave Pad

The envelope gives way to a slow sine sweeping the whole table, hollow to octave and back every ten seconds, under a slow amplitude: a pad whose register seems to rise and fall while its pitch holds.

```calmsynth
load "patches/pluck/Hollow Octave Pluck CL.calmsynth"
set "morph depth" maximum 0
set "amp env" attack 0.8
set "amp env" sustain 1
set "amp env" release 1.5
insert sine free
rename "free VA1" sweep
set sweep frequency 0.1
modulate sweep audio WT1 frame 0 1
setting WT1 unison 3
set WT1 detune 0.12
set "voice sum" dB -8.5
save "patches/pad/Hollow Octave Pad CL.calmsynth"
```

### 7.2. Hollow Reed Lead

Mono and gliding, resting at the hollow end with a sustain: a reedy, clarinet-coloured lead, whose front still flicks through the saw.

```calmsynth
load "patches/pluck/Hollow Octave Pluck CL.calmsynth"
mono glide
glide time 0.06
set "amp env" attack 0.02
set "amp env" sustain 0.85
set "morph depth" maximum 0.35
set "voice sum" dB 0
save "patches/lead/Hollow Reed Lead CL.calmsynth"
```

### 7.3. Octave Glass Keys

The other way round: the frame rests at the octave end and the envelope pulls it down toward the saw with each note, so a struck key's octave is its body and the note's own harmonics flash at the front. The velocity and the fullness macro are turned round with it: a harder note pulls further toward the saw, and the macro moves the rest from the octave toward the saw. A longer decay makes it a key.

```calmsynth
load "patches/pluck/Hollow Octave Pluck CL.calmsynth"
set WT1 frame 1
set "morph depth" maximum -0.35
set "velocity reach" maximum -0.25
set "fullness reach" maximum -0.5
set "amp env" decay 3.5
set "amp env" release 0.5
set "voice sum" dB -1
save "patches/key/Octave Glass Keys CL.calmsynth"
```
