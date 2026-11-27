# Sci-Fi Drone

The drone under a spaceship's corridor or an alien planet is a steady low tone that never quite repeats itself. An LFO would repeat; the Lorenz attractor does not. Its three outputs wander chaotically, each in its own way, so three things moved by them drift apart and back without ever falling into a pattern. Here they move a comb's ringing pitch, a low pass's cutoff, and the shift of a frequency shifter, over two saws an octave apart.

## 1. Two saws, slowly beating

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Put a second saw beside the first, an octave down and 7 hundredths of a semitone further, and pitch the first up by 5 hundredths: the two beat against each other a few times a minute, the slowest movement in the drone. An envelope on the voice sum's amplitude fades the drone in over 1.5 seconds and out over 3 when the key comes up.

```calmsynth
new "Sci-Fi Drone.calmsynth"
replace WT1 saw
insert saw beside VA1
set VA2 pitch -12.07
set VA1 pitch 0.05
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 1.5
set "amp env" sustain 1
set "amp env" release 3
```

## 2. A comb that rings

A comb before the voice sum's audio feeds the saws back through a delay one period long, so it rings at its pitch and every harmonic of it. Set 7 semitones above the note, a fifth, with a decay of 0.6 seconds and a mix of 0.25, it adds a metallic, hollow ring a fifth above the drone.

```calmsynth
insert comb before "voice sum" audio
rename comb1 ring
set ring pitch 7
set ring decay 0.6
set ring mix 0.25
```

## 3. Chaos

Insert the Lorenz attractor free and slow it to 0.3 of its own time a second, so its x crosses from one side to the other every three seconds or so, never on the beat. Its x moves the comb's pitch 5 semitones either way, so the ring slides between intervals above the drone; its z moves a low pass's cutoff, resting at 1500 Hz, from 800 Hz below to 2500 above, opening and closing the drone in loops.

```calmsynth
insert lorenz free
rename "free Lorenz1" chaos
set chaos speed 0.3
modulate chaos x ring pitch -5 5
insert "low pass" before "voice sum" audio
rename filter1 filter
set filter cutoff 1500
modulate chaos z filter cutoff -800 2500
```

Measured with movement, the brightness swings over an octave and a half and the upper bands rise and fall by 20 dB or more, at rates that come and go, no one of them holding.

## 4. Swirl and space

A frequency shifter after the voice sum moves every frequency up by half a hertz and mixes it with the sound as it is, half and half, so each harmonic beats against its shifted copy once every two seconds, a slow swirl. The Lorenz's y adds up to 1.5 Hz either way to the left side's shift alone, so the left swirls faster and slower than the right and the drone moves across the stereo field. A reverb after it, with a decay of 6 seconds and a mix of 0.25, gives it a hall.

```calmsynth
insert "frequency shifter" before master audio
rename shifter1 swirl
set swirl shift 0.5
modulate chaos y swirl shift -1.5 1.5 --side left
insert reverb before master audio
rename reverb1 space
set space mix 0.25
set space decay 6
insert compressor before master audio
rename comp1 leveller
set leveller threshold -24
set leveller ratio 3
set leveller attack 0.007
set leveller release 0.15
set leveller makeup 7.5
set "voice sum" dB -1.5
```

Last, a compressor after the reverb, with a threshold of -24 dB, a ratio of 3, and a slow release of 0.15 seconds, so that when the chaos lines the comb and the filter up into a loud moment, or a macro piles on ring or reverb, the drone is held near one level rather than jumping. Its makeup of 7.5 dB, after it, sets the patch's loudness; the voice sum's dB, before it, mostly sets how hard it works.

## 5. Macros

Motion multiplies the Lorenz's speed by up to 6, from a slow drift to a nervous flicker. Metal adds up to 0.4 to the comb's mix and 1.4 seconds to its decay, from a hint of ring to a struck sheet of metal; a comb rings louder the longer it rings, so the same macro takes 6 dB off the voice sum. Space amount adds up to 0.3 to the reverb's mix and 4 seconds to its decay, and takes 2 dB off the voice sum.

```calmsynth
insert macro free
rename "free macro1" motion
modulate motion value chaos speed 1 6
insert macro free
rename "free macro1" metal
setting metal macro 2
modulate metal value ring mix 0 0.4
modulate metal value ring decay 0 1.4
modulate metal value "voice sum" dB 0 -6
insert macro free
rename "free macro1" "space amount"
setting "space amount" macro 3
modulate "space amount" value space mix 0 0.3
modulate "space amount" value space decay 0 4
modulate "space amount" value "voice sum" dB 0 -2
save "patches/fx/Sci-Fi Drone CL.calmsynth"
```

## 6. The family

Each of these starts from Sci-Fi Drone and changes one thing or a few.

### 6.1. Nervous Drone

The Lorenz at 2, nearly seven times as fast: the comb and the filter jitter rather than drift, a machine about to fail.

```calmsynth
load "patches/fx/Sci-Fi Drone CL.calmsynth"
set chaos speed 2
save "patches/fx/Nervous Drone CL.calmsynth"
```

### 6.2. Metal Drone

The comb's mix at 0.6 and its decay at 2 seconds: the saws are heard mostly through the ring, a hull groaning as the ring's pitch slides. With the mix this high, more of it changes little, so the metal macro is made again on the decay alone, up to 8 seconds of ring.

```calmsynth
load "patches/fx/Sci-Fi Drone CL.calmsynth"
set ring mix 0.6
set ring decay 2
set "voice sum" dB -6
set leveller makeup 7
remove metal
insert macro free
rename "free macro1" metal
setting metal macro 2
modulate metal value ring decay 0 6
save "patches/fx/Metal Drone CL.calmsynth"
```

### 6.3. Deep Space Drone

The saws an octave lower, the low pass resting at 600 Hz, and the reverb at 10 seconds with a mix of 0.35: a far, dark rumble with the ring floating over it.

```calmsynth
load "patches/fx/Sci-Fi Drone CL.calmsynth"
set VA1 pitch -11.95
set VA2 pitch -24.07
set filter cutoff 600
set space decay 10
set space mix 0.35
set leveller makeup 8.5
save "patches/fx/Deep Space Drone CL.calmsynth"
```
