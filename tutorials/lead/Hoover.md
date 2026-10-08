# Hoover

The hoover is the Roland Alpha Juno's "What the" patch as rave records used it from 1991 on: a thick, chorused stack of pulse-width-modulated saws that swoops up into every note and dives down out of it. Two ideas make it. A pitch envelope bends each note up from a few semitones below, and, because the same envelope falls again when the key is let go, drops it back down on the release. A pulse-width warp moved by a slow LFO, under a chorus, gives the stack its seasick churn.

## 1. The saw stack

A wavetable oscillator with a saw table, four copies 0.3 semitones out, at random phases, in place of VA1.

```calmsynth
new "Hoover.calmsynth"
insert wavetable beside VA1
remove VA1
table harmonics WT1 "1 / h"
table rename WT1 saw
setting WT1 unison 4
set WT1 detune 0.3
setting WT1 "random phase" 1
```

## 2. Pulse width on a saw

The Alpha Juno could modulate the width of its saw as well as its square, squeezing the saw's ramp into part of the cycle. The wavetable oscillator's pulse-width warp does the same to any table: at 0 the saw is as it is; as the warp rises the ramp is played in less of the cycle and the rest is held, which thins and hollows the saw. A sine LFO, inserted free, at 0.6 Hz, sweeps the warp from 0 to 0.7 and back, so the tone churns slowly whatever is played.

```calmsynth
setting WT1 "warp mode" "pulse width"
insert sine free
rename "free VA1" "pwm lfo"
set "pwm lfo" frequency 0.6
modulate "pwm lfo" audio WT1 warp 0 0.7
rename mod1 "pwm depth"
```

## 3. The octave below

A second wavetable oscillator beside the first, a plain saw an octave down, gives the hoover its weight. It is a single copy, with no detune: the copies above already churn, and two copies an octave down would beat slowly enough to make the bottom of each note swell and vanish.

```calmsynth
insert wavetable beside WT1
table harmonics WT2 "1 / h"
table rename WT2 saw
set WT2 pitch -12
```

## 4. The swoop

An envelope on the voice sum's amplitude, full while the key is held, releases over 0.35 seconds. A second envelope, the pitch envelope, has the same release and an attack of 0.15 seconds, and modulates both oscillators' pitch from -5 semitones, where it is at 0, to 0, where it is at its peak. So each note starts a fourth below and slides up into tune over 0.15 seconds, holds there, and when the key is let go slides back down a fourth as it fades: the hoover's swoop in and dive out.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.01
set "amp env" sustain 1
set "amp env" release 0.35
insert envelope free
rename "free env1" "pitch env"
set "pitch env" attack 0.15
set "pitch env" sustain 1
set "pitch env" release 0.35
modulate "pitch env" level WT1 pitch -5 0
rename mod2 "swoop depth"
modulate "pitch env" level WT2 pitch -5 0
rename mod2 "low swoop depth"
```

## 5. Chorus and voice

The Alpha Juno's chorus is half the sound. A chorus after the voice sum, three copies at a depth of 4 milliseconds swinging at 0.7 Hz, mixed half in, spreads the stack wide and adds a second, slower churn to the PWM's. The hoover is played as a line: mono with glide, 80 milliseconds from note to note, so a legato phrase slides between its notes and swoops only when a note starts after silence.

```calmsynth
insert chorus before master audio
set chorus1 mix 0.5
set chorus1 depth 4
set chorus1 rate 0.7
setting chorus1 copies 3
mono glide
glide time 0.08
set "voice sum" dB -3
```

## 6. Macros

Swoop, the main gesture, deepens the pitch envelope, up to an octave below at its top, from a scoop to a siren. PWM deepens the pulse-width sweep by up to 0.25 more. Chorus brings the chorus's mix up to 0.8.

```calmsynth
insert macro free
rename "free macro1" swoop
modulate swoop value "swoop depth" minimum 0 -7
modulate swoop value "low swoop depth" minimum 0 -7
insert macro free
rename "free macro1" pwm
setting pwm macro 2
modulate pwm value "pwm depth" maximum 0 0.25
insert macro free
rename "free macro1" chorus
setting chorus macro 3
modulate chorus value chorus1 mix 0 0.3
save "patches/lead/Hoover CL.calmsynth"
```

## 7. The family

Each starts from Hoover and changes a few things.

### 7.1. Hoover Bass

The whole patch an octave down, through a low pass at 2 kHz that keeps the churn but loses the fizz: the hoover as a rave bassline, as in hardcore and later in jungle.

```calmsynth
load "patches/lead/Hoover CL.calmsynth"
set WT1 pitch -12
set WT2 pitch -24
insert "low pass" before "voice sum" audio
set filter1 cutoff 2000
set "voice sum" dB 1.5
save "patches/bass/Hoover Bass CL.calmsynth"
```

### 7.2. Hoover Dive

The swoop made slower and deeper: the pitch envelope's attack at 0.4 seconds from a full octave below, and its release at 0.8, with the amplitude's release to match, so each note rises like a siren and falls away like an air-raid warning winding down.

```calmsynth
load "patches/lead/Hoover CL.calmsynth"
set "swoop depth" minimum -12
set "low swoop depth" minimum -12
set "pitch env" attack 0.4
set "pitch env" release 0.8
set "amp env" release 0.8
set "voice sum" dB -3
save "patches/lead/Hoover Dive CL.calmsynth"
```

### 7.3. Hoover Chords

Poly, with eight voices, and no glide: the hoover played as chords, each note of a chord swooping up into it together, the rave stab of a breakdown. Chords are louder than single notes, so the voice sum comes down.

```calmsynth
load "patches/lead/Hoover CL.calmsynth"
voices 8
set "voice sum" dB -10
save "patches/pad/Hoover Chords CL.calmsynth"
```
