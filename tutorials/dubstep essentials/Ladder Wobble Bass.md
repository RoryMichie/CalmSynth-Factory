# Ladder Wobble Bass

The oldest of the families, and still 8 percent of the dubstep presets measured (studies/dubstep-basses.md, section 5.4): a bright layer through a low pass whose cutoff the LFO raises from a few hundred hertz to the top and lets fall. Of every family it is the only one whose roll-off moves more than its centroid, 2.7 octaves against 2.3, as only a low pass takes the top away. The library's Wobble Bass (tutorials/bass/Wobble Bass.md) teaches the wobble itself; this one puts it on the skeleton every patch of this pack shares, with the sub going straight out and the layer through the shaper and the three-band compressor, and uses Serum's MG ladder as the presets do.

## 1. The ladder

The layer's low pass is replaced by the digital ladder, Serum's MG filter, at 24 dB an octave with a little resonance, its feedback 1.2 (Serum's resonance knob at 0.3, the feedback four times it). Its cutoff rests at nothing and is given its whole travel by a function, `150 * 2 ^ (5.7 * x)`, 150 Hz at x of 0 and 5.7 octaves higher, 7.8 kHz, at x of 1.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
replace tone dladder
set tone cutoff 0
set tone feedback 1.2
insert function free --name "cut path"
setting "cut path" formula "150 * 2 ^ (5.7 * x)"
modulate "cut path" out tone cutoff 150 7800
```

## 2. The clock as a swell

The clock is redrawn as the presets' commonest wobble shape, a rise and fall of two bent segments: up from nothing to full over 250 ms, starting slowly and arriving fast, then down to nothing over 230 ms the same way round, and 20 ms of silence. It drives the cutoff's path. At half a bar, half the speed of the other patches here, it is the presets' second commonest length.

```calmsynth
setting clock points 3
set clock "point 1 start" 0
set clock "point 1 length" 0.25
setting clock "point 1 curve" curved
set clock "point 1 halfway" 0.3
set clock "point 2 start" 1
set clock "point 2 length" 0.23
setting clock "point 2 curve" curved
set clock "point 2 halfway" 0.7
set clock "point 3 start" 0
set clock "point 3 length" 0.02
set clock speed 0.5
modulate clock audio "cut path" x 0 1
set output dB -0.4
save "patches/dubstep essentials/Ladder Wobble Bass CL.calmsynth"
```

`movement --notes F1:4` reads the mids and upper mids each moving 36 to 39 dB at 1 Hz, half a bar, and the centroid 1.8 octaves.

## 3. The family

### 3.1. Ladder Wobble Bass Quarter

The clock at its full speed again, a quarter bar a stroke.

```calmsynth
load "patches/dubstep essentials/Ladder Wobble Bass CL.calmsynth"
set clock speed 1
save "patches/dubstep essentials/Ladder Wobble Bass Quarter CL.calmsynth"
```
