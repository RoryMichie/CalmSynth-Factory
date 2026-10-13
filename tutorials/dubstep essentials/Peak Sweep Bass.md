# Peak Sweep Bass

The commonest voice filter in the dubstep presets measured (studies/dubstep-basses.md, section 3.5) is not a low pass. It is Serum's HP 12: a 12 dB high pass into a resonant peak, its cutoff resting low, 50 to 75 Hz, and the LFO raising it about four octaves while the peak above it moves too. As the high pass rises the layer loses its body; as the peak moves, a band of harmonics a third of an octave wide stands 8 to 10 dB above the rest and travels, which the ear takes as a vowel. In 12 percent of the presets this is the part that makes most of the movement, more than any other single part.

This tutorial takes Gated Sub Bass, redraws its clock as a stroke that jumps open and dies away, and lets the same clock pull a high pass and a peak through every stroke.

## 1. A stroke instead of a gate

The clock is redrawn in three points: up from nothing in 20 ms, then falling from full to nothing over 400 ms along a curve that falls fast and then lingers (its halfway at 0.3: at half the time, 30 percent of the height is left), then 80 ms of silence. The stroke modulation from Gated Sub Bass, the clock multiplying the layer's level directly, now follows this shape: each stroke is a hit that decays, as the tearout presets' are. The low pass that darkened the layer is passed by, so the top is open for the peak to work in.

```calmsynth
load "patches/dubstep essentials/Gated Sub Bass CL.calmsynth"
bypass tone
setting clock points 3
set clock "point 1 start" 0
set clock "point 1 length" 0.02
set clock "point 2 start" 1
set clock "point 2 length" 0.4
setting clock "point 2 curve" curved
set clock "point 2 halfway" 0.3
set clock "point 3 start" 0
set clock "point 3 length" 0.08
```

## 2. A high pass rising as the stroke dies

The ear hears a cutoff's travel in octaves, so a function stands between the clock and the cutoff: `70 * 2 ^ (5 * x)` is 70 Hz at x of 0 and 5 octaves higher, 2.24 kHz, at x of 1: past the presets' median travel of 4.2 octaves, so that the stroke thins to almost nothing but its top. The clock drives x the other way round, from 1 at its lowest to 0 at its highest, so the high pass sits at 70 Hz at the start of each stroke and rises as the stroke dies away: every hit starts full and thins as it fades. The function's output adds to the cutoff by its own range, so its numbers pass through unchanged, and the cutoff's own rest is set to 0.

```calmsynth
set "low cut" cutoff 0
set "low cut" Q 2
insert function free --name "cut path"
setting "cut path" formula "70 * 2 ^ (5 * x)"
modulate clock audio "cut path" x 1 0
modulate "cut path" out "low cut" cutoff 70 2240
```

## 3. The peak

A peak filter, placed after the three-band compressor so that the compressor cannot level it back down (before it, the peak measured only 8.5 dB above the partials around it at the stroke's top): the state-variable filter's peak response, at Q 5, lifts a narrow band about 14 dB above the rest, past the hardest quarter of the presets, whose strongest formant or resonance stands a median 18 dB and a quarter of them 26 dB above the partials around it once everything else in the chain has had its say. A function of its own moves it four octaves, from 220 Hz to 3.5 kHz, by the same clock and the same way round, so the vowel rises as the stroke thins.

```calmsynth
insert peak before output audio --name vowel
set vowel cutoff 0
set vowel Q 5
insert function free --name "vowel path"
setting "vowel path" formula "220 * 2 ^ (4 * x)"
modulate clock audio "vowel path" x 1 0
modulate "vowel path" out vowel cutoff 220 3520
set output dB -11
save "patches/dubstep essentials/Peak Sweep Bass CL.calmsynth"
```

`render --tap "vowel cutoff"` reads the peak at 3.5 kHz as each stroke opens and at 220 Hz as it ends, every 0.5 s. Measured on a held F1, the centroid travels 3.2 octaves a stroke, past the presets' upper quartile of 2.3 (it was 1.1 before the travel and the peak were pushed), and the low mids move 42 dB.

## 4. The family

### 4.1. Peak Sweep Bass Ringing

The peak's Q nearly doubled, to 9: the band is narrower and stands about 19 dB up, nearer a whistle than a vowel.

```calmsynth
load "patches/dubstep essentials/Peak Sweep Bass CL.calmsynth"
set vowel Q 9
set output dB -13.5
save "patches/dubstep essentials/Peak Sweep Bass Ringing CL.calmsynth"
```

### 4.2. Notch Cut Bass

Serum's HN 12: the high pass into a notch rather than a peak. The same travel takes a narrow band out instead of lifting one, so the stroke is hollowed rather than voiced.

```calmsynth
load "patches/dubstep essentials/Peak Sweep Bass CL.calmsynth"
setting vowel response notch
set vowel Q 1.5
set output dB -4
save "patches/dubstep essentials/Notch Cut Bass CL.calmsynth"
```

### 4.3. Peak Sweep Bass Slow

The clock at half speed: a stroke half a bar long, the vowel rising slowly enough to be followed.

```calmsynth
load "patches/dubstep essentials/Peak Sweep Bass CL.calmsynth"
set clock speed 0.5
set output dB -12
save "patches/dubstep essentials/Peak Sweep Bass Slow CL.calmsynth"
```
