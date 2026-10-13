# Talking EQ Bass

A vowel is two or three resonances of the throat, the formants, and what makes one vowel into another is where they sit. In 5 percent of the dubstep presets measured the part that moves most is not a filter at all but the EQ: its two bands set as bells, raised 6 to 12 dB, and moved by LFOs, often in opposite directions (studies/dubstep-basses.md, section 5.8). Two peaks travelling apart and together over a full spectrum are a crude vocal tract. Of every family this one moves the spectrum's centroid furthest, a median 2.5 octaves.

This tutorial takes Gated Sub Bass, opens its top, redraws the clock as a hump, and moves two bells against each other through every stroke.

## 1. The clock as a hump

Three points: up from nothing to full over 250 ms in a straight line, down to nothing over 230 ms, and 20 ms of silence. The opening shuts each stroke at its ends, where the hump is under a tenth.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
bypass tone
setting clock points 3
set clock "point 1 start" 0
set clock "point 1 length" 0.25
set clock "point 2 start" 1
set clock "point 2 length" 0.23
set clock "point 3 start" 0
set clock "point 3 length" 0.02
```

## 2. Two bells

Two bell bands after the layer's low cut, each 12 dB up at Q 4, about a third of an octave wide. The first, the lower formant, rises from 300 Hz to 1.2 kHz as the hump rises; the second falls from 2.4 kHz to 800 Hz at the same time, through functions that make each travel even in octaves. At the top of the hump they have crossed, and the vowel has turned from an "oo" with its formants far apart to an "ah" with them close together.

```calmsynth
insert bell before "layer level" audio --name "low formant"
set "low formant" gain 12
set "low formant" Q 4
set "low formant" frequency 0
insert function free --name "low path"
setting "low path" formula "300 * 2 ^ (2 * x)"
modulate clock audio "low path" x 0 1
modulate "low path" out "low formant" frequency 300 1200
insert bell before "layer level" audio --name "high formant"
set "high formant" gain 12
set "high formant" Q 4
set "high formant" frequency 0
insert function free --name "high path"
setting "high path" formula "2400 * 2 ^ (-1.585 * x)"
modulate clock audio "high path" x 0 1
modulate "high path" out "high formant" frequency 800 2400
set output dB -2.5
save "patches/dubstep essentials/Talking EQ Bass CL.calmsynth"
```

`movement --notes F1:4` reads the mids, 500 Hz to 2 kHz, moving 14.5 dB at 2 Hz as the formants cross through them, and the centroid 1.1 octaves, from 430 to 930 Hz.

## 3. The family

### 3.1. Talking EQ Bass Chatter

The clock at twice the speed, an eighth of a bar a stroke: the vowels come faster than words, a chatter.

```calmsynth
load "patches/dubstep essentials/Talking EQ Bass CL.calmsynth"
set clock speed 2
save "patches/dubstep essentials/Talking EQ Bass Chatter CL.calmsynth"
```
