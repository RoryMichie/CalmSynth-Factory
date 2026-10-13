# Poly-Mod Bell

The Prophet-5's poly-mod section lets each voice's second oscillator, and its filter envelope, bend the pitch of its first oscillator. With the second oscillator at audio rate this is frequency modulation, the same idea as the DX7's, done with analog oscillators: new partials appear either side of the note's own, at distances set by the second oscillator's pitch, and where that pitch is not a whole multiple of the note's, they are out of tune with it, which is what makes a bell a bell. With the filter envelope also turning the modulation up at the start of each note and letting it fall, the clang comes at the strike and dies away, leaving the plain tone. This tutorial builds a poly-mod bell from a saw straight into the voice sum.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A bell rings and fades whether the key is held or not. An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1, with no sustain and an exponential decay of 3 seconds to fall 60 dB; the release is exponential too, 1.2 seconds, so a note let go early still rings a little.

```calmsynth
new "Poly-Mod Bell.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" "decay shape" exponential
set "amp env" decay 3
set "amp env" sustain 0
setting "amp env" "release shape" exponential
set "amp env" release 1.2
```

## 2. The carrier

The Prophet's first oscillator, the one whose pitch is bent, is the carrier. A triangle is the right shape for a bell: it has few harmonics of its own, so the partials the modulation makes are heard clearly instead of being buried in a saw's.

```calmsynth
setting VA1 shape triangle
```

## 3. The filter and its envelope

The ladder low pass at 1200 Hz with key tracking of 0.8, and an envelope opening it by 5000 Hz and falling with no sustain, exponentially, 60 dB in 1.5 seconds. The strike is bright and the ring darkens as it fades, as a struck bell's upper partials die first.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 1200
set filter Q 1.2
setting filter "key tracking" 0.8
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 5000
setting "filter env" "decay shape" exponential
set "filter env" decay 1.5
set "filter env" sustain 0
```

## 4. The modulator: poly-mod

The Prophet's second oscillator is the modulator. A triangle inserted free comes as an LFO, so turn it into a voice's oscillator: per voice, following the key, with its edges smoothed. Its pitch is 17.57 semitones up, a ratio of 2.76 to the note, the ratio of a struck bar's second mode to its first. The modulation makes partials at the note's pitch plus and minus whole multiples of osc B's: at 1.76, 3.76, 4.52 and 6.52 times the note, none of them harmonics, the inharmonic shimmer of a bell. A ratio of exactly 3.5 would be a trap: its partials would all be multiples of half the note, and the bell would be heard an octave below the key.

```calmsynth
insert triangle free
rename "free VA1" "osc B"
voicing "osc B" per-voice
setting "osc B" "key tracking" 1
setting "osc B" "edge smoothing" smooth
set "osc B" pitch 17.57
```

The Prophet's poly-mod bends the carrier's pitch, and CalmSynth could do the same through VA1's pitch input. But a pitch in semitones bends exponentially, as far up as down in musical terms and so further up than down in hertz, and to clang it must bend by octaves, which drags the note's average pitch far sharp of the key. Prophet players fought that with the tuning knob. VA1's phase input gives the same partials with none of the drift: it pushes the wave along by a share of a cycle, and a push that swings at osc B's rate makes the same sidebands as bending the pitch would, with the note staying in tune. It is the DX7's way, and here it is the honest way to the Prophet's sound.

Osc B's audio moves VA1's phase by 0.02 of a cycle either way, which on its own is a faint, constant shimmer. The filter envelope then adds up to 0.22 of a cycle either way to that depth, as the Prophet's poly-mod filter envelope amount does: at the strike the strongest of the new partials are as loud as the note, and as the envelope falls, so does the clang, leaving the triangle. The modulation is renamed "poly mod".

```calmsynth
modulate "osc B" audio VA1 phase -0.02 0.02
rename mod3 "poly mod"
modulate "filter env" level "poly mod" maximum 0 0.22
modulate "filter env" level "poly mod" minimum 0 -0.22
```

## 5. Velocity and space

A harder strike is louder and clangs more: velocity adds -10 to 0 dB to the voice sum, and up to 0.15 of a cycle either way to the poly mod's depth. A reverb after the voice sum, at 0.2 and 3 seconds, lets the bells ring in a space.

```calmsynth
modulate note velocity "voice sum" dB -10 0
modulate note velocity "poly mod" maximum 0 0.15
modulate note velocity "poly mod" minimum 0 -0.15
insert reverb before master audio
rename reverb1 reverb
set reverb mix 0.2
set reverb decay 3
```

## 6. Macros

Clang adds up to 0.3 of a cycle either way to the poly mod's depth, so the sidebands outweigh the note: the bell turns to a gong. Ratio raises osc B by up to 12 semitones, sweeping osc B's ratio from 2.76 to 5.52: every step of the way it is a different metal, some nearly harmonic and some sour. Decay lengthens the ring by up to 3 seconds, and takes the voice sum down by up to 3 dB, as longer rings pile up under one another. Space raises the reverb by up to 0.3.

```calmsynth
insert macro free
rename "free macro1" clang
modulate clang value "poly mod" maximum 0 0.3
modulate clang value "poly mod" minimum 0 -0.3
insert macro free
rename "free macro1" ratio
setting ratio macro 2
modulate ratio value "osc B" pitch 0 12
insert macro free
rename "free macro1" decay
setting decay macro 3
modulate decay value "amp env" decay 0 3
modulate decay value "voice sum" dB 0 -3
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb mix 0 0.3
save "patches/key/Poly-Mod Bell CL.calmsynth"
```

## 7. The family

Each of these starts from Poly-Mod Bell.

### 7.1. Poly-Mod Glass

With osc B at a ratio of 7.1, 33.94 semitones up, the partials the modulation makes are high and thin, and the tone under them is the plain triangle: struck glass rather than a bell.

```calmsynth
load "patches/key/Poly-Mod Bell CL.calmsynth"
set "osc B" pitch 33.94
save "patches/key/Poly-Mod Glass CL.calmsynth"
```

### 7.2. Poly-Mod Gong

With osc B at a ratio of 1.41, 5.94 semitones up, and the constant shimmer under the clang four times as deep, the partials crowd in around the note and below it, and keep on after the clang has gone: a dark gong.

```calmsynth
load "patches/key/Poly-Mod Bell CL.calmsynth"
set "osc B" pitch 5.94
set "poly mod" maximum 0.08
set "poly mod" minimum -0.08
set "amp env" decay 5
save "patches/key/Poly-Mod Gong CL.calmsynth"
```

### 7.3. Poly-Mod Pluck

With the ring cut to 0.7 seconds and the filter's fall to 0.4, the bell becomes a short metallic pluck for arpeggios. A short note has less in it to hear, so the voice sum comes up 7 dB.

```calmsynth
load "patches/key/Poly-Mod Bell CL.calmsynth"
set "amp env" decay 0.7
set "filter env" decay 0.4
set "voice sum" dB 7
save "patches/pluck/Poly-Mod Pluck CL.calmsynth"
```
