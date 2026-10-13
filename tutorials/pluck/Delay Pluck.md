# Delay Pluck

The progressive house pluck, as Deadmau5 and Eric Prydz used it: a short, resonant note whose echoes are half the riff. Two ideas make it. The note is a saw and a square an octave above through a resonant Korg 35 low pass, plucked open by an envelope. The echo after it is synced and runs at two times at once: a dotted eighth on the left and a crotchet on the right, so each note's repeats fall in a different place on each side, and a plain line of eighths turns into a syncopated pattern spread across the stereo field.

## 1. Saw and square

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The starting patch's saw, and a square beside it an octave up. The square has no even harmonics, so an octave above the saw it reinforces the saw's 2nd, 6th, 10th harmonics and so on, and the pair is heard as one hollow, bright tone.

```calmsynth
new "Delay Pluck.calmsynth"
replace WT1 saw
insert square beside VA1
set VA2 pitch 12
```

## 2. The amplitude

No sustain: the note falls exponentially, 60 dB in half a second, held or not, and a key let go early falls in 0.3 seconds.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" "decay shape" exponential
setting "amp env" "release shape" exponential
set "amp env" attack 0.001
set "amp env" decay 0.5
set "amp env" sustain 0
set "amp env" release 0.3
```

## 3. The Korg 35 pluck

The Korg 35 low pass, the MS-20's filter, rests at 600 Hz with its resonance at 0.5, where it rings a little and its saturation thickens what it rings. An envelope adds up to 4000 Hz to the cutoff and falls exponentially, 60 dB in 0.35 seconds, so each note opens with a resonant "pew" and closes to a soft tone. The note's velocity takes up to 2000 Hz off that reach, so softer notes pluck darker.

```calmsynth
insert "Korg 35 low pass" before "voice sum" audio
rename korg1 filter
set filter cutoff 600
set filter resonance 0.5
insert envelope free
rename "free env1" "filter env"
setting "filter env" "decay shape" exponential
set "filter env" attack 0.001
set "filter env" decay 0.35
set "filter env" sustain 0
modulate "filter env" level filter cutoff 0 4000
rename mod2 "pluck depth"
modulate note velocity "pluck depth" maximum -2000 0
```

## 4. The echo at two times

An echo after the voice sum, tempo sync on, at 0.375 seconds: a dotted eighth at 120 beats a minute, and at any tempo. Each repeat is 6 dB under the one before, its low cut at 250 Hz and high cut at 3500 Hz, so the repeats are darker and thinner than the notes, and darken further each time round. The mix is 0.25.

The echo's time is stereo, and a modulation can reach one side of it alone. A constant, inserted free, gives out 1; modulated onto the time's right side from 0 to 0.125, it adds 0.125 seconds there, and is named the right time, so the right side repeats at 0.5 seconds, a crotchet, while the left stays at the dotted eighth. Every note now echoes on the left three sixteenths later and on the right four, and those echoes echo again at their own spacing: the repeats drift apart side to side and back into step every three beats.

```calmsynth
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -6
set echo1 mix 0.25
set echo1 "low cut" 250
set echo1 "high cut" 3500
insert constant free
rename "free const1" "right offset"
modulate "right offset" out echo1 time 0 0.125 --side right
rename mod2 "right time"
insert "lush reverb" before master audio
rename "lush reverb1" reverb
set reverb mix 0.12
set "voice sum" dB 8.5
```

## 5. Macros

Echo, the main gesture, raises the feedback by up to 4 dB, to -2 dB a repeat, from a few echoes to a trail that builds through a whole phrase; it also brings the mix up by 0.1, and lowers the voice sum by up to 1.5 dB, as the repeats pile up and the whole grows louder. Cutoff raises the filter's rest by up to 2500 Hz. Decay lengthens the filter envelope by up to 0.5 seconds. Space brings up the reverb and raises the voice sum to keep the loudness.

```calmsynth
insert macro free
rename "free macro1" echo
modulate echo value echo1 feedback 0 4
modulate echo value echo1 mix 0 0.1
modulate echo value "voice sum" dB 0 -1.5
insert macro free
rename "free macro1" cutoff
setting cutoff macro 2
modulate cutoff value filter cutoff 0 2500
insert macro free
rename "free macro1" decay
setting decay macro 3
modulate decay value "filter env" decay 0 0.5
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb mix 0 0.25
modulate space value "voice sum" dB 0 2.5
save "patches/pluck/Delay Pluck CL.calmsynth"
```

## 6. The family

Each starts from Delay Pluck and changes a few things.

### 6.1. Delay Pluck Triplet

The left side at a crotchet triplet, a third of a second, and the right at a crotchet: the repeats swing against a straight beat, falling into step every two beats.

```calmsynth
load "patches/pluck/Delay Pluck CL.calmsynth"
set echo1 time 0.3333
set "right time" maximum 0.1667
save "patches/pluck/Delay Pluck Triplet CL.calmsynth"
```

The right side is the left's time and the right time modulation's maximum added, 0.3333 + 0.1667 seconds: half a second, as before.

### 6.2. Delay Pluck Soft

The filter's resonance down to 0.2, its rest at 400 Hz, and the envelope opening it only 2000 Hz: a round, muted pluck whose echoes are little more than a pulse, for under a vocal.

```calmsynth
load "patches/pluck/Delay Pluck CL.calmsynth"
set filter resonance 0.2
set filter cutoff 400
set "pluck depth" maximum 2000
set "voice sum" dB 9.5
save "patches/pluck/Delay Pluck Soft CL.calmsynth"
```

### 6.3. Delay Pluck Resonant

The filter's resonance at 0.85, near where the Korg 35 screams, and its saturation at 2: each note's "pew" becomes a squelch, the acid end of progressive house.

```calmsynth
load "patches/pluck/Delay Pluck CL.calmsynth"
set filter resonance 0.85
set filter saturation 2
set "voice sum" dB 7
save "patches/pluck/Delay Pluck Resonant CL.calmsynth"
```
