# Grain Halo Pad

The granulator is the grain engine turned on live sound: it keeps the last seconds of what goes through it, and plays grains of that memory back, each from a different moment, each moved in pitch. Set an octave up and scattered over a second and a half, its grains are the chord as it was a moment ago, an octave higher, flickering across the stereo field: a halo that trails the chord and catches up with it when it is held. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. A soft saw chord

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The starting saw under a gentle envelope, through a low pass at 1800 Hz: the grains will add the brightness.

```calmsynth
new "Grain Halo Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.5
set "amp env" sustain 1
set "amp env" release 2.5
insert "low pass" before "voice sum" audio
rename filter1 tone
set tone cutoff 1800
```

## 2. The granulator

After the voice sum, so it hears the whole chord. Every grain is pitched 12 semitones up. Twenty-five grains a second, each 0.15 seconds long, overlap about four deep. Each begins 0.3 seconds back in the memory and up to 1.5 seconds further back, so the halo is the last moments of the chord smeared together; when the chord changes, the old chord lingers in the halo for a second or two before the new one replaces it. Each grain is panned at random to anywhere between the two sides, and half of them play backwards, which turns their fronts into swells. At a mix of 0.4, the chord is still the larger part of the sound.

```calmsynth
insert granulator before master audio
rename granulator1 halo
set halo pitch 12
set halo length 0.15
set halo density 25
set halo position 0.3
set halo "position spread" 1.5
set halo "pan spread" 1
set halo reverse 0.5
set halo mix 0.4
```

Measured on a held chord against the same patch with the granulator's mix at 0, the halo moves the centroid from 389 to 470 Hz and widens the sound, the sides from 11.4 dB under the middle to 9.7.

## 3. A room

```calmsynth
insert reverb before master audio
set reverb1 mix 0.2
set reverb1 decay 4
set "voice sum" dB -5
```

## 4. Macros

Halo, the main gesture, brings the grains up to wholly wet, until the chord is heard only through its trail of octaves; the grains' peaks pile up as they take over, so it lowers the voice sum a little as it goes. Scatter reaches further back into the memory, up to four and a half seconds, so a progression blurs together. Grain size lengthens the grains up to four times, from a flicker toward a smooth, choir-like layer. Space brings in the reverb, lowering the voice sum as it does.

```calmsynth
insert macro free
rename "free macro1" "halo amount"
modulate "halo amount" value halo mix 0 0.6
modulate "halo amount" value "voice sum" dB 0 -2.5
insert macro free
rename "free macro1" scatter
setting scatter macro 2
modulate scatter value halo "position spread" 0 3
insert macro free
rename "free macro1" "grain size"
setting "grain size" macro 3
modulate "grain size" value halo length 1 4
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
modulate space value reverb1 decay 0 5
modulate space value "voice sum" dB 0 -4
save "patches/pad/Grain Halo Pad CL.calmsynth"
```

## 5. The family

Each of these starts from Grain Halo Pad and changes one thing or a few.

### 5.1. Grain Halo Pad Fifths

With the grains a fifth up instead of an octave, the halo adds a chord of fifths above the chord: brighter in harmony, and stranger.

```calmsynth
load "patches/pad/Grain Halo Pad CL.calmsynth"
set halo pitch 7
save "patches/pad/Grain Halo Pad Fifths CL.calmsynth"
```

### 5.2. Grain Undertow Pad

With the grains an octave down, the halo is a shadow under the chord instead of above it: a dark, churning trail of the chord's last moments.

```calmsynth
load "patches/pad/Grain Halo Pad CL.calmsynth"
set halo pitch -12
set tone cutoff 2500
save "patches/pad/Grain Undertow Pad CL.calmsynth"
```

### 5.3. Grain Halo Pad Reversed

With every grain played backwards and each 0.4 seconds long, the halo is a slow tide of swells, each rising into the moment it was taken from.

```calmsynth
load "patches/pad/Grain Halo Pad CL.calmsynth"
set halo reverse 1
set halo length 0.4
set halo density 12
save "patches/pad/Grain Halo Pad Reversed CL.calmsynth"
```
