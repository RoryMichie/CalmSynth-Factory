# Lorenz Drone

The Lorenz attractor is three numbers that move smoothly for ever without repeating and without running away: Edward Lorenz's model of air rising and falling, which he found in 1963 could not be predicted far ahead however exactly it was started. Its x swings between two sides, lingering on each for a while and crossing at moments no one can foresee. As a modulator it is an LFO that never loops. This patch is a drone of a saw and its fifth that the attractor keeps moving: x opens and closes the filter, y moves it across the stereo field, z bends the fifth in and out of tune, and a sample and hold reads x at every beat and plays it, through a scale, as a melody an octave above.

Hold one key. The patch never plays the same bar twice.

## 1. The melody's voice

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The starting saw becomes a triangle, an octave up, the melody's voice. A gain after it, renamed melody level, will be its envelope's. Its 3 dB puts the melody about 4 dB under the drone of two saws, as a triangle has far less in it than a saw.

```calmsynth
new "Lorenz Drone.calmsynth"
replace WT1 saw
setting VA1 shape triangle
rename VA1 melody
set melody pitch 12
insert gain before "voice sum" audio
rename gain1 "melody level"
set "melody level" dB 3
```

## 2. The drone

Two saws, inserted before the voice sum's audio input, sound beside the melody: one at the key and one a fifth above. A ladder low pass, inserted before the voice sum's audio, takes all three, at 700 Hz with a Q of 1.5. An envelope on the voice sum's amplitude swells in over 1.5 seconds, holds at full while the key is down, and dies away over 3 seconds after it comes up.

```calmsynth
insert saw before "voice sum" audio
rename VA1 pad
insert saw beside pad
rename VA1 "pad two"
set "pad two" pitch 7
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 700
set filter Q 1.5
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 1.5
set "amp env" sustain 1
set "amp env" release 3
```

## 3. The attractor

The Lorenz module is global, so every voice hears the same weather. Its speed is how many of the system's units of time pass each second; at 0.4, x crosses from one side to the other every two or three seconds on average, and never at a steady rate. Its three outputs are each declared from -1 to 1.

* x moves the filter's cutoff from 500 Hz below its rest to 1500 Hz above: the drone is dark while x lingers on one side, bright on the other, and sweeps between as it crosses.
* y, which moves much like x and a little ahead of it, pans the drone up to halfway to each side, through a pan after the voice sum.
* z, which rises and falls in loops without crossing sides, bends the fifth up to 0.15 semitones sharp or flat, so it beats against the root's third harmonic, slowly and then quickly and then not at all.

```calmsynth
insert lorenz free
rename "free lorenz1" lorenz
set lorenz speed 0.4
modulate lorenz x filter cutoff -500 1500
insert pan before master audio
modulate lorenz y pan1 pan -0.5 0.5
modulate lorenz z "pad two" pitch -0.15 0.15
```

## 4. The melody from the attractor

A sample and hold with its source set to input holds whatever comes into its audio input, taking a new value at each cycle of its frequency. At 2 Hz with tempo sync, restarting with the note, it reads the attractor's x once a beat and holds it. A map turns the held value into a note: nine entries, ins evenly from -1 to 1, outs the minor pentatonic from the key to its twelfth, 0, 3, 5, 7, 10, 12, 15, 17, and 19 semitones. As x lingers on one side, the melody circles a few neighbouring notes; as it crosses, the melody leaps to the other side's notes. x seldom reaches its ends, so the outer notes are rare and the middle ones common.

```calmsynth
insert "sample and hold" free
rename "free S&H1" stepper
setting stepper source input
set stepper frequency 2
setting stepper "tempo sync" on
setting stepper retrigger "every note"
connect lorenz x stepper audio
insert map free
rename "free map1" scale
connect stepper audio scale in
setting scale entries 9
set scale "entry 1 in" -1.0
set scale "entry 1 out" 0
set scale "entry 2 in" -0.75
set scale "entry 2 out" 3
set scale "entry 3 in" -0.5
set scale "entry 3 out" 5
set scale "entry 4 in" -0.25
set scale "entry 4 out" 7
set scale "entry 5 in" 0.0
set scale "entry 5 out" 10
set scale "entry 6 in" 0.25
set scale "entry 6 out" 12
set scale "entry 7 in" 0.5
set scale "entry 7 out" 15
set scale "entry 8 in" 0.75
set scale "entry 8 out" 17
set scale "entry 9 in" 1.0
set scale "entry 9 out" 19
modulate scale out melody pitch 0 19
```

## 5. A note at every beat

A square clock at the same 2 Hz, restarting with the note, gates an envelope on the melody's level: each beat the triangle is struck, rings with an exponential decay of 1.5 seconds, and is let go halfway through the beat over an exponential second, so each note overlaps the next. The drone's voice sum is brought down to set the loudness, and a lush reverb, modest at a mix of 0.2, gives it a room.

```calmsynth
insert square free
rename "free VA1" clock
set clock frequency 2
setting clock "tempo sync" on
setting clock retrigger "every note"
insert envelope free
rename "free env1" "melody env"
connect clock audio "melody env" gate
modulate "melody env" level "melody level" amplitude 0 1
set "melody env" attack 0.01
setting "melody env" "decay shape" exponential
set "melody env" decay 1.5
set "melody env" sustain 0
setting "melody env" "release shape" exponential
set "melody env" release 1
insert "lush reverb" before master audio
rename "lush reverb1" reverb
set reverb mix 0.2
set "voice sum" dB -3
```

## 6. Macros

Speed multiplies the attractor's speed by up to 4, so the weather turns faster and the melody leaps more often. Brightness raises the cutoff. Melody up brings the melody up by as much as 6 dB, in front of the drone. Space raises the reverb's mix; the lush reverb's mix takes the dry sound down as it brings the wet up, so space also raises the voice sum by up to 3 dB to keep the patch about as loud.

```calmsynth
insert macro free
rename "free macro1" speed
modulate speed value lorenz speed 1 4
insert macro free
rename "free macro1" brightness
setting brightness macro 2
modulate brightness value filter cutoff 0 2000
insert macro free
rename "free macro1" "melody up"
setting "melody up" macro 3
modulate "melody up" value "melody level" dB 0 6
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb mix 0 0.4
modulate space value "voice sum" dB 0 3
save "patches/pad/Lorenz Drone CL.calmsynth"
```

The speed's modulation multiplies, as the speed's connections do, from 1 at the macro's 0 to 4 at its top, so at 0 the patch is as built.

## 7. The family

### 7.1. Lorenz Drone Major

The map's outs moved to the major pentatonic: 0, 2, 4, 7, 9, 12, 14, 16, and 19. The same weather in a brighter key.

```calmsynth
load "patches/pad/Lorenz Drone CL.calmsynth"
set scale "entry 2 out" 2
set scale "entry 3 out" 4
set scale "entry 5 out" 9
set scale "entry 7 out" 14
set scale "entry 8 out" 16
save "patches/pad/Lorenz Drone Major CL.calmsynth"
```

### 7.2. Lorenz Drone Eighths

The sample and hold and the clock at 4 Hz: a note every eighth, the melody reading the attractor twice as often, so each lingering on one side is heard as a run of notes rather than one or two.

```calmsynth
load "patches/pad/Lorenz Drone CL.calmsynth"
set stepper frequency 4
set clock frequency 4
set "melody env" decay 0.8
save "patches/pad/Lorenz Drone Eighths CL.calmsynth"
```

### 7.3. Lorenz Drone Storm

The attractor at a speed of 3: the filter flaps, the stereo image swims, and the fifth beats fast, a drone in a gale. The melody, still reading x once a beat, now meets a side chosen nearly afresh each time, and leaps far more.

```calmsynth
load "patches/pad/Lorenz Drone CL.calmsynth"
set lorenz speed 3
save "patches/pad/Lorenz Drone Storm CL.calmsynth"
```
