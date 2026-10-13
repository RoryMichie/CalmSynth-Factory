# Prophet Strings

The Sequential Prophet-5 has no chorus and no ensemble effect, and yet its string pads are some of the widest of their time. Two things do it. Its oscillators are voltage controlled, and each voice's pair wanders a little in pitch on its own, so a chord is never quite in tune with itself and its notes beat against one another at rates that keep changing. And a string section brightens as it swells, the bows biting harder as they speed up, which a filter envelope slower than the amplitude's gives. This tutorial builds both from a saw straight into the voice sum.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1: an attack of 0.45 seconds, a sustain of 1, and a release of 0.9 seconds, the swell and fade of bowed strings.

```calmsynth
new "Prophet Strings.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.45
set "amp env" sustain 1
set "amp env" release 0.9
```

## 2. The filter, and the swell

The Prophet-5's filter is a four-pole low pass; the 24 dB ladder stands in for it. It rests low, at 900 Hz with a Q of 0.9, and with key tracking of 0.7 the high notes of a chord keep their edge.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 900
set filter Q 0.9
setting filter "key tracking" 0.7
```

A second envelope opens the filter by up to 2500 Hz. Its attack is 0.8 seconds, nearly twice the amplitude's, so the note gets louder first and brighter after: the swell has a shape inside it, dull to bright, as a bow digging in. It then settles to 0.6 of the way open. The modulation is renamed "swell depth", as velocity will move it.

```calmsynth
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 2500
rename mod2 "swell depth"
set "filter env" attack 0.8
set "filter env" decay 1.5
set "filter env" sustain 0.6
set "filter env" release 0.9
```

## 3. Two oscillators, wandering

A second saw beside the first, nine cents sharp, gives each voice a slow beat of its own. Then a Lorenz module set per voice wanders each voice's pitches its own way: its x output moves the first saw by up to 6 cents either way, its y output the second by up to 8. The Lorenz attractor never repeats, and each voice starts it at a slightly different place, so within a second or two every note of a chord is wandering differently. The beating between notes, and between the two saws of each note, speeds up and slows down all the time. That is the ensemble, made without any effect.

```calmsynth
insert saw beside VA1
set VA2 pitch 0.09
insert lorenz free
rename "free Lorenz1" drift
voicing drift per-voice
set drift speed 0.4
modulate drift x VA1 pitch -0.06 0.06
modulate drift y VA2 pitch -0.08 0.08
```

## 4. Thinning the bottom

A string pad that sits in a mix leaves the bass to the bass. A high pass at 120 Hz after the filter takes away the lowest fundamentals of a chord played low, so the pad stays clear of a bass line and does not muddy when it is played with both hands.

```calmsynth
insert "high pass" before "voice sum" audio
rename filter1 "low cut"
set "low cut" cutoff 120
```

## 5. Velocity, space, and loudness

Strings are played with dynamics: velocity adds -8 to 0 dB to the voice sum, so a soft chord is quiet, and adds up to 1500 Hz to how far the swell opens the filter, so a hard chord is brighter as well as louder. A reverb after the voice sum, at 0.15, gives the hall.

```calmsynth
modulate note velocity "voice sum" dB -8 0
modulate note velocity "swell depth" maximum 0 1500
insert reverb before master audio
rename reverb1 reverb
set reverb mix 0.15
set reverb decay 2.5
set "voice sum" dB -8.5
```

## 6. Macros

Brightness opens the filter by up to 3000 Hz. Attack lengthens both envelopes' attacks by up to 2 seconds together, so a slow swell keeps its dull-to-bright shape. Drift speed adds up to 1 to the Lorenz module's speed, from 0.4 to 1.4, from a slow wander to a quick shimmer like a chorus. Space raises the reverb by up to 0.3, taking the voice sum down by up to 2 dB to make room for the tail.

```calmsynth
insert macro free
rename "free macro1" brightness
modulate brightness value filter cutoff 0 3000
insert macro free
rename "free macro1" attack
setting attack macro 2
modulate attack value "amp env" attack 0 2
modulate attack value "filter env" attack 0 2
insert macro free
rename "free macro1" "drift speed"
setting "drift speed" macro 3
modulate "drift speed" value drift speed 0 1
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb mix 0 0.3
modulate space value "voice sum" dB 0 -2
save "patches/pad/Prophet Strings CL.calmsynth"
```

## 7. The family

Each of these starts from Prophet Strings.

### 7.1. Prophet Strings Steady

With the drift muted, each voice's two saws beat at one steady rate and every note of a chord is exactly in tune with the others, as a digital synthesizer's are: play the two one after the other to hear what the wandering was doing. Muting the Lorenz module silences its modulations, so the pitches rest where they are set.

```calmsynth
load "patches/pad/Prophet Strings CL.calmsynth"
mute drift
save "patches/pad/Prophet Strings Steady CL.calmsynth"
```

### 7.2. Prophet Strings Octaves

With the second saw an octave up, the pad has the Prophet's high, glassy string sound, violins doubled by violas an octave down.

```calmsynth
load "patches/pad/Prophet Strings CL.calmsynth"
set VA2 pitch 12.09
save "patches/pad/Prophet Strings Octaves CL.calmsynth"
```

### 7.3. Prophet Strings Slow

With both attacks at 1.5 seconds and the filter's at 2.5, the pad rises out of nothing under a held chord, a cinematic swell.

```calmsynth
load "patches/pad/Prophet Strings CL.calmsynth"
set "amp env" attack 1.5
set "filter env" attack 2.5
set "amp env" release 2
save "patches/pad/Prophet Strings Slow CL.calmsynth"
```
