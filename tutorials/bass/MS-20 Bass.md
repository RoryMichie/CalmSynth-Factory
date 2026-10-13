# MS-20 Bass

The Korg MS-20 has two filters in series, a high pass and then a low pass, and both of them resonate. Turn both peaks up and the sound is squeezed between two whistles, with the high pass cutting the bottom away and ringing where it cuts, and the low pass ringing at the top: a hollow, snarling band that moves as either cutoff moves. The filters are the Korg 35 circuit, which saturates inside its own feedback loop, so pushed hard they growl rather than simply get louder. This tutorial builds an MS-20 bass from a saw straight into the voice sum.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1: a gentle fall to a sustain of 0.7, and a short release of 60 milliseconds, as a bass line wants.

```calmsynth
new "MS-20 Bass.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" decay 0.5
set "amp env" sustain 0.7
set "amp env" release 0.06
```

## 2. The high pass

The Korg 35 high pass first, at 160 Hz with its resonance at 0.75. Below 160 Hz it cuts, by 12 dB an octave; at 160 Hz it rings, a peak that brings out whatever harmonic of the note is nearest. On a bass this takes away the boom and puts a knock in its place.

```calmsynth
insert "Korg 35 high pass" before "voice sum" audio
rename korg1 "high pass"
set "high pass" cutoff 160
set "high pass" resonance 0.75
```

## 3. The low pass

Then the Korg 35 low pass, between the high pass and the voice sum, at 400 Hz with its resonance at 0.7 and its saturation at 2, enough that the loop inside the filter clips softly on loud notes. Between the two filters the note is a band from about 160 to 400 Hz with a ringing edge at each end.

```calmsynth
insert "Korg 35 low pass" before "voice sum" audio
rename korg1 "low pass"
set "low pass" cutoff 400
set "low pass" resonance 0.7
set "low pass" saturation 2
```

## 4. The envelope on the low pass

An envelope adds up to 3000 Hz to the low pass's cutoff and falls exponentially, 60 dB in half a second, to a sustain of 0.1: each note snaps open and closes, the low pass's peak sweeping down through the harmonics. The modulation is renamed "eg depth", and the note's velocity adds up to 2000 Hz to it, so a hard note snaps wider.

```calmsynth
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level "low pass" cutoff 0 3000
rename mod2 "eg depth"
setting "filter env" "decay shape" exponential
set "filter env" decay 0.5
set "filter env" sustain 0.1
modulate note velocity "eg depth" maximum 0 2000
```

## 5. The second oscillator, and one voice

The MS-20's second oscillator, a square an octave below. Its fundamental is below the high pass and mostly cut, but its harmonics fill the band between the filters. Then mono with retriggering: one note at a time, each starting afresh.

```calmsynth
insert square beside VA1
set VA2 pitch -12
mono retrigger
```

## 6. Macros

Cutoff opens the low pass by up to 2500 Hz, and high pass raises the high pass by up to 800 Hz: the two knobs an MS-20 player works against each other, narrowing and widening the band. Peak raises both resonances by up to 0.25, to the edge of singing, and takes the voice sum down 3 dB as the peaks grow louder. Drive adds up to 2 to the low pass's saturation, from a soft clip to a growl; a saturated note is denser and so louder, and drive takes the voice sum down 3 dB to match.

```calmsynth
insert macro free
rename "free macro1" cutoff
modulate cutoff value "low pass" cutoff 0 2500
insert macro free
rename "free macro1" "high cut"
setting "high cut" macro 2
modulate "high cut" value "high pass" cutoff 0 800
insert macro free
rename "free macro1" peak
setting peak macro 3
modulate peak value "high pass" resonance 0 0.25
modulate peak value "low pass" resonance 0 0.25
modulate peak value "voice sum" dB 0 -3
insert macro free
rename "free macro1" drive
setting drive macro 4
modulate drive value "low pass" saturation 0 2
modulate drive value "voice sum" dB 0 -3
save "patches/bass/MS-20 Bass CL.calmsynth"
```

## 7. The family

Each of these starts from MS-20 Bass.

### 7.1. MS-20 Bass Growl

With the saturation at 3, near the 4 that the filter takes at most, and both resonances at 0.9, the loop inside the low pass clips on every note and the two peaks scream against each other.

```calmsynth
load "patches/bass/MS-20 Bass CL.calmsynth"
set "low pass" saturation 3
set "low pass" resonance 0.9
set "high pass" resonance 0.9
set "voice sum" dB -3
save "patches/bass/MS-20 Bass Growl CL.calmsynth"
```

### 7.2. MS-20 Bass Hollow

With the second oscillator taken away and the high pass at 300 Hz, only the middle of the note is left: a nasal, hollow bass that cuts through a mix on small speakers.

```calmsynth
load "patches/bass/MS-20 Bass CL.calmsynth"
remove VA2
set "high pass" cutoff 300
save "patches/bass/MS-20 Bass Hollow CL.calmsynth"
```

### 7.3. MS-20 Lead

The same voice played high, with the second oscillator at the note's pitch instead of an octave below, the low pass more open, and a 60 millisecond glide between keys held together: the MS-20 lead of a great deal of electronic music.

```calmsynth
load "patches/bass/MS-20 Bass CL.calmsynth"
set VA2 pitch 0
set "high pass" cutoff 300
set "low pass" cutoff 900
mono glide
glide time 0.06
set "voice sum" dB -1.5
save "patches/lead/MS-20 Lead CL.calmsynth"
```
