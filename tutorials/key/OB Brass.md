# OB Brass

The Oberheim brass, the sound of the OB-X and OB-Xa played in big chords, has two things the other polysynths of its day did not. Its filter is the SEM's, a state variable filter of 12 dB an octave rather than 24, which lets more of the saws' upper harmonics through and so sounds brighter and more open at the same cutoff, with a round, fat resonance. And each voice was a card of its own, built from parts that were never quite alike, so every note of a chord is tuned and filtered a little differently from the others. This tutorial builds both from a saw straight into the voice sum.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1: an attack of 20 milliseconds, the time a brass section takes to speak, a fall to a sustain of 0.8, and a release of 0.3 seconds.

```calmsynth
new "OB Brass.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.02
set "amp env" decay 0.6
set "amp env" sustain 0.8
set "amp env" release 0.3
```

## 2. The state variable filter

The low pass from the state variable filters is the SEM's. Put it before the voice sum's audio, at 600 Hz with a Q of 1.4, a little body at the cutoff, and key tracking of 0.6.

```calmsynth
insert "low pass" before "voice sum" audio
rename filter1 filter
set filter cutoff 600
set filter Q 1.4
setting filter "key tracking" 0.6
```

## 3. The brass envelope

What makes a synthesizer sound like brass is the filter opening after the note starts, not with it: a horn's tone brightens as the player's lips lock into the note. An envelope adds up to 4000 Hz to the cutoff, with an attack of 70 milliseconds, more than three times the amplitude's, so each chord is heard first dull and then blaring; it then falls over 0.6 seconds to a sustain of 0.3, where the held chord keeps a warm edge. The modulation is renamed "brass depth".

```calmsynth
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 4000
rename mod2 "brass depth"
set "filter env" attack 0.07
set "filter env" decay 0.6
set "filter env" sustain 0.3
set "filter env" release 0.3
```

## 4. Two saws

A second saw beside the first, with the two twelve cents apart, six either side of the note, so the note stays centred while the two beat. Oberheim brass is detuned more widely than most, which is part of why it sounds like a section rather than one player.

```calmsynth
insert saw beside VA1
set VA1 pitch -0.06
set VA2 pitch 0.06
```

## 5. The voice cards

A sample and hold draws a random number from -1 to 1. Set per voice and retriggered at every note, with a rate so slow that it never draws again, it gives each note one number of its own, held for as long as the note lasts: a voice card. That number moves the second saw's pitch by up to 8 cents either way, so each note's beat is at a rate of its own; moves the filter's cutoff by up to 200 Hz either way, so some notes of a chord are a little brighter than others; and shifts the first saw's phase by up to half a cycle either way and the second's by up to a quarter the other way, so the notes of a chord do not all start their waves together, as free-running analog oscillators never do. Without that last, every saw in a chord would jump at the same instant at the start of the chord, a peak several decibels above the sound around it.

```calmsynth
insert "sample and hold" free
rename "free S&H1" "voice card"
voicing "voice card" per-voice
setting "voice card" retrigger "every note"
set "voice card" frequency 0.01
modulate "voice card" audio VA2 pitch -0.08 0.08
modulate "voice card" audio filter cutoff -200 200
modulate "voice card" audio VA1 phase -0.5 0.5
modulate "voice card" audio VA2 phase 0.25 -0.25
```

## 6. Velocity, space, and loudness

A harder chord blares more: velocity adds up to 2000 Hz to the brass depth, and -6 to 0 dB to the voice sum. A reverb after the voice sum, mixed at 0.12, puts the section in a hall.

```calmsynth
modulate note velocity "brass depth" maximum 0 2000
modulate note velocity "voice sum" dB -6 0
insert reverb before master audio
rename reverb1 reverb
set reverb mix 0.12
set reverb decay 2
set "voice sum" dB -7
```

## 7. Macros

Brass, the main gesture, adds up to 4000 Hz to how far the envelope opens the filter: from mellow horns to a blare. Brightness opens the filter's resting cutoff by up to 2000 Hz. Swell lengthens both attacks by up to half a second together, so the chord swells in and the filter opens behind it. Space raises the reverb by up to 0.3, and takes the voice sum down by up to 2 dB to make room for its tail.

```calmsynth
insert macro free
rename "free macro1" brass
modulate brass value "brass depth" maximum 0 4000
insert macro free
rename "free macro1" brightness
setting brightness macro 2
modulate brightness value filter cutoff 0 2000
insert macro free
rename "free macro1" swell
setting swell macro 3
modulate swell value "amp env" attack 0 0.5
modulate swell value "filter env" attack 0 0.5
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb mix 0 0.3
modulate space value "voice sum" dB 0 -2
save "patches/key/OB Brass CL.calmsynth"
```

## 8. The family

Each of these starts from OB Brass.

### 8.1. OB Brass Stab

With no sustain on either envelope and a short decay, every chord is a hit that dies within half a second, the stab of eighties pop and of house music after it.

```calmsynth
load "patches/key/OB Brass CL.calmsynth"
set "amp env" sustain 0
set "amp env" decay 0.45
set "filter env" decay 0.3
set "filter env" sustain 0
set "voice sum" dB -4
save "patches/key/OB Brass Stab CL.calmsynth"
```

### 8.2. OB Brass Muted

The SEM's filter gives a band pass from the same circuit. With the response set to band pass, the bottom of each note goes as well as the top, and what is left is the nasal middle: brass played with a mute in the bell. The band pass takes away most of the sound's power, so the voice sum comes up 11 dB.

```calmsynth
load "patches/key/OB Brass CL.calmsynth"
setting filter response "band pass"
set filter Q 2
set "voice sum" dB 4
save "patches/key/OB Brass Muted CL.calmsynth"
```

### 8.3. OB Brass Low

With a third saw an octave below, the section gains its trombones and tubas: the same blare with a floor under it.

```calmsynth
load "patches/key/OB Brass CL.calmsynth"
insert saw beside VA2
set VA3 pitch -12
set "voice sum" dB -8.5
save "patches/key/OB Brass Low CL.calmsynth"
```
