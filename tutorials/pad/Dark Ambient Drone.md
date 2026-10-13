# Dark Ambient Drone

The drone of dark ambient music, of Lustmord and of every horror score, is a low, thick tone that never settles: a stack of detuned saws held under a closed, resonant filter, a bed of rumbling noise beneath it, the filter wandering by itself, and a long, dark hall around it all. It is meant to be held for a long time, on one or two low notes. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. A very slow envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Three seconds to fade in, six to fade out: the drone rises out of nothing and sinks back into it.

```calmsynth
new "Dark Ambient Drone.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 3
set "amp env" sustain 1
set "amp env" release 6
```

## 2. Six saws, wide apart

Replace VA1 with a wavetable oscillator, write a saw into its table, and give it six copies spread 0.3 of a semitone to the outermost. On a low note the copies beat against each other slowly and unevenly, which is the drone's churn.

```calmsynth
replace VA1 wavetable
table harmonics WT1 "1 / h" --phase "0"
table rename WT1 "drone saw"
setting WT1 unison 6
setting WT1 "random phase" 1
set WT1 detune 0.3
```

## 3. A closed, resonant filter

The ladder's 24 dB low pass at 280 Hz keeps only the bottom of the saws, and a Q of 2.5 makes it ring a little at the cutoff, so the harmonics that pass near it growl as the copies beat through it. The cutoff does not follow the key: the drone is dark on every note.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 280
set filter Q 2.5
```

## 4. Rumble

Brown noise falls 6 dB an octave, so it is mostly rumble. Inserted free with a gain after it, and the gain wired into the filter beside the saws, it is filtered with them, the resonance colouring it too.

```calmsynth
insert "brown noise" free
insert gain free
rename "free gain1" rumble
connect "free noise1" audio rumble audio
connect rumble audio filter audio
```

Measured on a held C2 and G2, the noise alone through the filter is about 6 dB under the saws, and the drone's periodicity falls from 0.85 without it to 0.69 with it: a tone with grit under it rather than a noise.

## 5. Unrest

The Lorenz module, at a speed of 0.08, swings so slowly that a lobe can last ten seconds; its x output moves the cutoff 150 Hz either way. The filter opens and closes by itself, at no rate that repeats.

```calmsynth
insert lorenz free
rename "free Lorenz1" unrest
set unrest speed 0.08
modulate unrest x filter cutoff -150 150
rename mod2 "unrest depth"
```

## 6. A dark hall

The lush reverb, Surge's second, is the long one: a decay of 8 seconds, and its damping lowered to 3000 Hz so the tail is dark too.

```calmsynth
insert "lush reverb" before master audio
rename "lush reverb1" hall
set hall mix 0.3
set hall decay 8
set hall damping 3000
set "voice sum" dB -5
```

## 7. Macros

Open, the main gesture, lifts the cutoff by up to 1200 Hz, from a growl to a snarl. Unrest quickens the Lorenz up to seven times and doubles its sweep. Rumble raises the noise by up to 9 dB. Space lengthens the hall and brings in more of it. The lush reverb's mix crossfades, taking the dry drone down as the hall comes up, and the hall's wet sound is quieter than the drone, measured at 4.6 dB down at the top; so unlike the other pads' space macros this one raises the voice sum as it goes.

```calmsynth
insert macro free
rename "free macro1" open
modulate open value filter cutoff 0 1200
insert macro free
rename "free macro1" "unrest amount"
setting "unrest amount" macro 2
modulate "unrest amount" value unrest speed 1 7
modulate "unrest amount" value "unrest depth" minimum 0 -150
modulate "unrest amount" value "unrest depth" maximum 0 150
insert macro free
rename "free macro1" "rumble amount"
setting "rumble amount" macro 3
modulate "rumble amount" value rumble dB 0 9
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value hall mix 0 0.3
modulate space value hall decay 0 12
modulate space value "voice sum" dB 0 4
save "patches/pad/Dark Ambient Drone CL.calmsynth"
```

## 8. The family

Each of these starts from Dark Ambient Drone and changes one thing or a few.

### 8.1. Abyss Drone

With the saws an octave down and the cutoff at 180 Hz, the drone is felt more than heard: a pressure under a mix.

```calmsynth
load "patches/pad/Dark Ambient Drone CL.calmsynth"
set WT1 pitch -12
set filter cutoff 180
set "voice sum" dB -4.5
save "patches/pad/Abyss Drone CL.calmsynth"
```

### 8.2. Resonant Drone

With the Q at 5 and the cutoff at 500 Hz, the filter sings: as the Lorenz moves the cutoff, it picks out one harmonic of the saws after another, a slow, eerie melody of overtones over the drone.

```calmsynth
load "patches/pad/Dark Ambient Drone CL.calmsynth"
set filter Q 5
set filter cutoff 500
set "voice sum" dB -8
save "patches/pad/Resonant Drone CL.calmsynth"
```

### 8.3. Storm Drone

With the rumble 9 dB louder and the Lorenz four times as fast and sweeping twice as far, the drone heaves: the noise surges with the filter, like weather. The voice sum comes down 2.5 dB for the louder noise.

```calmsynth
load "patches/pad/Dark Ambient Drone CL.calmsynth"
set rumble dB 9
set unrest speed 0.3
set "unrest depth" minimum -300
set "unrest depth" maximum 300
set "voice sum" dB -7.5
save "patches/pad/Storm Drone CL.calmsynth"
```
