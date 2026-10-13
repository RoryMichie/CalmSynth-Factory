# Juno Pad

The Roland Juno-60 and Juno-106 have one oscillator a voice, and it does not drift: it is digitally controlled, so every voice is in tune with every other. The Juno's warmth comes from elsewhere. The one oscillator gives a saw and a pulse at once, from the same ramp, with a square an octave below them; the pulse's width swings slowly under an LFO; and everything goes through a bucket-brigade chorus that is the sound of the instrument as much as its oscillator is. This tutorial builds that pad, and shows how a pulse whose width moves is made from two saws.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A pad fades in and out. An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1, with an attack of 0.6 seconds, a sustain of 1, and a release of 1.2 seconds, so chords swell in and overlap as they change.

```calmsynth
new "Juno Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.6
set "amp env" sustain 1
set "amp env" release 1.2
```

## 2. The filter

The Juno's filter is a four-pole low pass, built from transconductance amplifiers rather than transistors, but close enough in sound to a ladder. For a pad it sits open, at 1800 Hz, with a Q of 1, no more than a little shape at the cutoff, and key tracking of 0.5, so the top of a chord is not dulled.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 1800
set filter Q 1
setting filter "key tracking" 0.5
```

## 3. A pulse from two saws

A pulse wave is a saw minus the same saw shifted along in time. Where the two ramps overlap they cancel, and what is left is a step up where one saw jumps and a step down where the other does: a pulse whose width is how far apart the two jumps are. Shifted half a cycle, the pulse is a square; shifted nine tenths, a narrow pulse, thin and nasal. This is how the Juno makes its pulse, by comparing its one ramp against a level, and it means the pulse is in step with the saw at every moment.

So: put a phase inverter before the filter's audio input, so that VA1 is turned upside down on its way in, and set VA1's phase to 0.72 of a cycle. Then insert a saw beside the phase inverter, which goes straight into the filter. The two saws add to the shifted saw subtracted from the plain one: a pulse 72 percent wide, and since both oscillators start each note at the same place, the width is exact.

```calmsynth
insert "phase inverter" before filter audio
rename "phase inverter1" "pulse invert"
set VA1 phase 0.72
insert saw beside "pulse invert"
```

A pulse of 72 percent sounds the same as one of 28 percent, as one is the other upside down; the width moves the timbre most between 50 percent, the square, and the narrow end. A sine inserted free at 0.7 Hz moves VA1's phase by 0.22 of a cycle either way, so the width swings from 50 to 94 percent and back: the pulse thins, and fattens again, a little faster than once a second. Because the pulse is two saws, its harmonics come and go in a slow sweep, as if two oscillators were detuned, without any detune at all.

```calmsynth
insert sine free
rename "free VA1" "pwm lfo"
set "pwm lfo" frequency 0.7
modulate "pwm lfo" audio VA1 phase -0.22 0.22
rename mod2 "pwm depth"
```

## 4. The sub oscillator

The Juno's sub oscillator is a square an octave below, with its own level on the mixer. A gain inserted beside the phase inverter goes into the filter too; a square inserted before the gain's audio input feeds it. Set the square an octave down and the gain to -8 dB, so the sub fills out the bottom of a chord without booming.

```calmsynth
insert gain beside "pulse invert"
rename gain1 "sub level"
insert square before "sub level" audio
set VA3 pitch -12
set "sub level" dB -8
```

## 5. The chorus

The Juno's chorus is a bucket-brigade delay of a few milliseconds whose time swings under a slow triangle, mixed half and half with the dry sound, the two sides swinging opposite ways. Its first setting swings at about half a hertz. Insert a chorus after the voice sum, with a delay of 3.5 milliseconds swung 1.8 either way, at 0.5 Hz, mixed at 0.5. The pad widens into stereo and its pitch wavers very slightly, which is where the Juno's lushness lives.

```calmsynth
insert chorus before master audio
rename chorus1 chorus
set chorus rate 0.5
set chorus delay 3.5
set chorus depth 1.8
set chorus mix 0.5
```

## 6. Velocity, space, and macros

The Juno had no velocity, but a softly played pad should be quieter: velocity adds -6 to 0 dB to the voice sum. A reverb after the chorus, mixed at 0.15, puts the pad in a room.

```calmsynth
modulate note velocity "voice sum" dB -6 0
insert reverb before master audio
rename reverb1 reverb
set reverb mix 0.15
set reverb decay 3
set "voice sum" dB -3.5
```

Four macros. Brightness opens the filter by up to 4000 Hz. PWM deepens the width's swing, adding up to 0.05 of a cycle each way to the pwm depth, so the width reaches 99 percent and the pulse almost vanishes at the narrow end of each swing. Attack lengthens the swell by up to 2 seconds. Space raises the reverb's mix by up to 0.25, and takes the voice sum down by up to 2 dB, as the reverb's tail piles up under a held chord and makes it louder.

```calmsynth
insert macro free
rename "free macro1" brightness
modulate brightness value filter cutoff 0 4000
insert macro free
rename "free macro1" pwm
setting pwm macro 2
modulate pwm value "pwm depth" maximum 0 0.05
modulate pwm value "pwm depth" minimum 0 -0.05
insert macro free
rename "free macro1" attack
setting attack macro 3
modulate attack value "amp env" attack 0 2
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb mix 0 0.25
modulate space value "voice sum" dB 0 -2
save "patches/pad/Juno Pad CL.calmsynth"
```

## 7. The family

Each of these starts from Juno Pad.

### 7.1. Juno Pad Chorus II

The Juno's second chorus setting swings faster, at 0.83 Hz, and deeper. The pad shimmers rather than drifts.

```calmsynth
load "patches/pad/Juno Pad CL.calmsynth"
set chorus rate 0.83
set chorus depth 2.4
save "patches/pad/Juno Pad Chorus II CL.calmsynth"
```

### 7.2. Juno Strings

With the sub taken out, the attack shortened, and the pulse width swinging fast and shallow, the pad becomes the Juno's string ensemble: the quick width modulation is heard as many players slightly apart.

```calmsynth
load "patches/pad/Juno Pad CL.calmsynth"
remove VA3
remove "sub level"
set "amp env" attack 0.25
set "pwm lfo" frequency 4.5
set "pwm depth" minimum -0.1
set "pwm depth" maximum 0.1
save "patches/pad/Juno Strings CL.calmsynth"
```

### 7.3. Juno Pad Dark

With the cutoff at 600 Hz and a little more Q, the pad goes behind a mix, a bed for other parts rather than a part of its own.

```calmsynth
load "patches/pad/Juno Pad CL.calmsynth"
set filter cutoff 600
set filter Q 1.6
set "voice sum" dB -3.5
save "patches/pad/Juno Pad Dark CL.calmsynth"
```

### 7.4. Juno Brass

The Juno's brass is the same voice played as stabs. The amplitude opens at once and lets go quickly, the cutoff drops to 500 Hz, and an envelope opens the filter by 3000 Hz with an attack of 60 milliseconds, falling to a third over half a second: each chord has the swell and blare of a brass section's attack and then settles. It is played in chords, so it is kept with the keys. The voice sum comes up 1.5 dB, as the closed filter between stabs takes loudness away.

```calmsynth
load "patches/pad/Juno Pad CL.calmsynth"
set "amp env" attack 0.01
set "amp env" release 0.25
set filter cutoff 500
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 3000
set "filter env" attack 0.06
set "filter env" decay 0.5
set "filter env" sustain 0.35
set "filter env" release 0.3
set "voice sum" dB -2
save "patches/key/Juno Brass CL.calmsynth"
```
