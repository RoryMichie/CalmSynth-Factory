# Talking EQ Bass

A vowel is two or three resonances of the throat, the formants, and what makes one vowel into another is where they sit. In 5 percent of the dubstep presets measured the part that moves most is not a filter at all but the EQ: its two bands set as bells, raised 6 to 12 dB, and moved by LFOs, often in opposite directions (studies/dubstep-basses.md, section 5.8). Two peaks travelling apart and together over a full spectrum are a crude vocal tract. Of every family this one moves the spectrum's centroid furthest, a median 2.5 octaves.

This tutorial takes Gated Sub Bass, redraws the clock as a hump, which now also opens the skeleton's low pass and raises the layer's level as it rises, and moves two bells against each other through every stroke.

## 1. The clock as a hump

Three points: up from nothing to full over 250 ms in a straight line, down to nothing over 230 ms, and 20 ms of silence. The opening shuts each stroke at its ends, where the hump is under a tenth; between them the layer swells with the hump, and the skeleton's low pass opens from 200 Hz to 6.4 kHz and closes again, so the vowel is also a filter swell.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
setting clock points 3
set clock "point 1 start" 0
set clock "point 1 length" 0.25
set clock "point 2 start" 1
set clock "point 2 length" 0.23
set clock "point 3 start" 0
set clock "point 3 length" 0.02
```

## 2. Two bells

Two bell bands after the three-band compressor, where nothing levels them again (placed before the shaper, they measured only 10 dB above the partials around them at the stroke's top), each 24 dB up at Q 8, about a sixth of an octave wide: twice the presets' EQ bells, whose gains reach 9 to 12 dB in the upper quartile, so that each formant stands out of the saw as a vowel's do. The first, the lower formant, rises three octaves, from 250 Hz to 2 kHz, as the hump rises; the second falls 2.7 octaves, from 4 kHz to 600 Hz, at the same time, through functions that make each travel even in octaves. At the top of the hump they have crossed, and the vowel has turned from an "oo" with its formants far apart to an "ah" with them close together.

```calmsynth
insert bell before output audio --name "low formant"
set "low formant" gain 24
set "low formant" Q 8
set "low formant" frequency 0
insert function free --name "low path"
setting "low path" formula "250 * 2 ^ (3 * x)"
modulate clock audio "low path" x 0 1
modulate "low path" out "low formant" frequency 250 2000
insert bell before output audio --name "high formant"
set "high formant" gain 24
set "high formant" Q 8
set "high formant" frequency 0
insert function free --name "high path"
setting "high path" formula "4000 * 2 ^ (-2.737 * x)"
modulate clock audio "high path" x 0 1
modulate "high path" out "high formant" frequency 600 4000
set output dB -11.6
save "patches/dubstep essentials/Talking EQ Bass CL.calmsynth"
```

Measured on a held F1, the mids, 500 Hz to 2 kHz, move 29 dB a stroke as the formants cross through them (12 before the bells were raised to 24 dB, moved after the compressor, and the low pass made to swell with them), past the presets' median of 25, and the centroid travels 1.8 octaves.

## 3. The family

### 3.1. Talking EQ Bass Chatter

The clock at twice the speed, an eighth of a bar a stroke: the vowels come faster than words, a chatter.

```calmsynth
load "patches/dubstep essentials/Talking EQ Bass CL.calmsynth"
set clock speed 2
save "patches/dubstep essentials/Talking EQ Bass Chatter CL.calmsynth"
```
