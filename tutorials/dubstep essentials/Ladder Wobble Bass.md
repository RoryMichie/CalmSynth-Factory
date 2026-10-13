# Ladder Wobble Bass

The oldest of the families, and still 8 percent of the dubstep presets measured (studies/dubstep-basses.md, section 5.4): a bright layer through a low pass whose cutoff the LFO raises from a few hundred hertz to the top and lets fall. Of every family it is the only one whose roll-off moves more than its centroid, 2.7 octaves against 2.3, as only a low pass takes the top away. The library's Wobble Bass (tutorials/bass/Wobble Bass.md) teaches the wobble itself; this one puts it on the skeleton every patch of this pack shares, with the sub going straight out and the layer through the shaper and the three-band compressor, and uses Serum's MG ladder as the presets do.

## 1. The ladder

The layer's low pass is replaced by the digital ladder, Serum's MG filter, at 24 dB an octave with a little resonance, its feedback 2.4 (Serum's resonance knob at 0.6, the feedback four times it, past the upper quartile of the presets' resonance, 0.51): at the bottom of each swell the ladder sings at its cutoff. Replacing the low pass keeps what was connected to its cutoff, the clock's path through the tone function, so that path is reshaped rather than made again: `150 * 2 ^ (5.7 * x)`, 150 Hz at x of 0 and 5.7 octaves higher, 7.8 kHz, at x of 1, its modulation's ends set to match. That is twice the travel of the skeleton's own tone sweep and more than twice the presets' low-pass family's median centroid travel of 2.3 octaves.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
replace tone dladder
set tone cutoff 0
set tone feedback 2.4
setting "tone path" formula "150 * 2 ^ (5.7 * x)"
set "tone sweep" minimum 150
set "tone sweep" maximum 7800
```

## 2. The clock as a swell

The clock is redrawn as the presets' commonest wobble shape, a rise and fall of two bent segments: up from nothing to full over 250 ms, starting slowly and arriving fast, then down to nothing over 230 ms the same way round, and 20 ms of silence. It already drives the cutoff's path. At half a bar, half the speed of the other patches here, it is the presets' second commonest length.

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
set output dB -3
save "patches/dubstep essentials/Ladder Wobble Bass CL.calmsynth"
```

Measured on a held F1, the mids move 35 dB and the upper mids 39 a stroke, the presets' upper quartile, and the centroid travels 3.4 octaves.

## 3. The family

### 3.1. Ladder Wobble Bass Quarter

The clock at its full speed again, a quarter bar a stroke.

```calmsynth
load "patches/dubstep essentials/Ladder Wobble Bass CL.calmsynth"
set clock speed 1
save "patches/dubstep essentials/Ladder Wobble Bass Quarter CL.calmsynth"
```
