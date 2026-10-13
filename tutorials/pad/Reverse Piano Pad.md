# Reverse Piano Pad

Resampling turns a sound into a wavetable: the patch plays one held note at a rate where each period of the note is exactly one frame, so the table is the sound's timbre, period by period, from its strike to its fade. Played back with the frame moving forward, it is the sound again, at any pitch; held on one frame, it is that instant frozen; moved backward, it grows from the sound's mellow tail into its bright strike. This tutorial resamples the library's own 80s FM Piano into a table and plays it backward as a pad that swells into a struck piano.

## 1. Resampling the piano

Load the piano and insert a wavetable oscillator free: it is an LFO for all voices, connected to nothing, so it adds nothing to what the patch plays and is there only to hold the table. `table resample` plays the patch, here the piano, and cuts what it plays into 256 frames, and brings the whole table to a peak of 1 by one gain, so the frames keep their levels against one another. The FM piano's level holds better than its timbre: a frame's RMS falls only from 0.41 at the strike to 0.22 at the end, about 5 dB, so the table is mostly the piano's timbre and little of its fading level. `--seconds 0.75` plays it for three quarters of a second, the key whose periods last nearest to that: 256 periods in 0.75 seconds is about 340 Hz, F4. The piano's strike and the first part of its decay, where its timbre changes most, are spread across the whole table.

```calmsynth
new "Reverse Piano Pad.calmsynth"
load "patches/key/80s FM Piano CL.calmsynth"
insert wavetable free
table resample "free WT1" --seconds 0.75
table rename "free WT1" "FM Piano Strike"
table save "free WT1" "wavetables/FM Piano Strike.wav"
table show "free WT1"
```

`table show` gives a line a frame. The first quarter of the frames is the strike, with a brightness, the mean harmonic by power, from 47 to over 100: the FM piano's tine, high above the note. By frame 65 the brightness is under 2, and it falls on toward 1, a near sine, by the last frame. The loudest frame, the sixth, peaks at 1 and the last at 0.31, as the tine's sharp peaks go; the DC, what the wave sits on, is up to 0.11 in places, which a DC blocker will take away.

## 2. A new patch on the table

Start afresh and load the table from the file just saved into WT1, the wavetable oscillator a new patch starts with. The table was resampled at F4, but it has no pitch of its own: each frame is one period, played at whatever note is struck. A DC blocker between the oscillator and the voice sum takes away the offset the resample kept.

```calmsynth
new "Reverse Piano Pad.calmsynth"
wavetable WT1 "wavetables/FM Piano Strike.wav"
insert "dc blocker" before "voice sum" audio
```

## 3. Played backward

The frame rests at 0.5, a mellow frame of the piano's decay. An envelope rising over three seconds adds -0.45 to it, so a held note moves backward through the decay toward the strike, reaching frame 0.05 when the envelope is full, and the timbre brightens into the tine's metallic edge. Measured on a held chord, the spectrum's centroid stays near 250 Hz for the first second and climbs to 1.2 kHz by three seconds. An amplitude envelope with a slow attack swells it in.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 2.5
set "amp env" sustain 1
set "amp env" release 1.5
set WT1 frame 0.5
insert envelope free
rename "free env1" "strike env"
modulate "strike env" level WT1 frame 0 -0.45
rename mod2 "strike depth"
set "strike env" attack 3
set "strike env" sustain 1
set "strike env" release 1.5
```

## 4. Width and room

Three copies a little apart make it a pad, and a reverb mixed at 0.15 gives it a space.

```calmsynth
setting WT1 unison 3
set WT1 detune 0.12
insert reverb before master audio
set reverb1 mix 0.15
set "voice sum" dB -0.5
```

## 5. Macros

* strike: moves the frame's rest back toward the strike, adding -0.45, so the pad starts brighter and reaches the very first frames.
* swell: lengthens the strike envelope's attack by up to 6 seconds, for a slower bloom.
* detune: widens the copies' detune by up to 0.3 semitones.
* space: brings the reverb's mix up by 0.25.

```calmsynth
insert macro free
rename "free macro1" strike
modulate strike value WT1 frame 0 -0.45
insert macro free
rename "free macro1" swell
setting swell macro 2
modulate swell value "strike env" attack 0 6
insert macro free
rename "free macro1" detune
setting detune macro 3
modulate detune value WT1 detune 0 0.3
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
save "patches/pad/Reverse Piano Pad CL.calmsynth"
```

## 6. The family

### 6.1. Resynth Piano Keys

The table played forward is the piano again: the frame rests at the end of the table, and an envelope that starts full and falls in a straight line over 0.75 seconds, the length of the resample, subtracts from 1 down to nothing, so the frame runs from the strike to the tail at the speed the piano did. A key with one copy and a falling amplitude. It is the piano's timbre without its FM, so it can be bent by the table's own tools, but it plays every key with the timbre of F4.

```calmsynth
load "patches/pad/Reverse Piano Pad CL.calmsynth"
setting WT1 unison 1
set WT1 frame 1
set "strike depth" maximum -1
set "strike env" attack 0.001
set "strike env" decay 0.75
set "strike env" sustain 0
set "amp env" attack 0.002
setting "amp env" "decay shape" exponential
set "amp env" decay 3
set "amp env" sustain 0
set "amp env" release 0.4
set "voice sum" dB 4
save "patches/key/Resynth Piano Keys CL.calmsynth"
```

### 6.2. Frozen Piano Pad

One instant of the strike held still: the frame rests at 0.12, where the tine has just given way to the bell, the envelope does not move it, and a slow sine wanders it a little either side, so the frozen instant shimmers.

```calmsynth
load "patches/pad/Reverse Piano Pad CL.calmsynth"
set WT1 frame 0.12
set "strike depth" maximum 0
insert sine free
rename "free VA1" wander
set wander frequency 0.09
modulate wander audio WT1 frame -0.04 0.04
set "voice sum" dB 0.5
save "patches/pad/Frozen Piano Pad CL.calmsynth"
```

### 6.3. Reverse Piano Swell

The pad played as a key would be in reverse: no sustain on the amplitude, so the note dies away within half a second of reaching the strike, a reversed piano in a single gesture, three seconds long. The swell macro lengthens the amplitude's attack with the strike's, so the note still dies as it reaches the strike however slow the swell.

```calmsynth
load "patches/pad/Reverse Piano Pad CL.calmsynth"
set "amp env" attack 3
set "amp env" decay 0.5
set "amp env" sustain 0
set "amp env" release 0.3
modulate swell value "amp env" attack 0 6
set "voice sum" dB 1.5
save "patches/pad/Reverse Piano Swell CL.calmsynth"
```
