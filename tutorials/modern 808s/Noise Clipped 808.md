# Noise Clipped 808

White noise added to the sine before a clipper, rather than after it, does not sit on top of the note as a hiss. The clipper hears the sum, and where the sine is at its peaks the sum is already past the clipping point, so the noise riding on it is cut off with the peak; near the sine's zero crossings the sum is small and the noise goes through. The noise comes out in bursts, two to each cycle of the note, in time with it: at F1, 87 bursts a second. The ear hears that as grit belonging to the note, a buzzing roughness that moves with it, not as a separate noise. This tutorial builds it on Sine 808 and measures the gating.

## 1. Noise beside the sine

A white noise oscillator beside the sine, into the voice sum, so the amplitude envelope shapes both. Its stereo is off, so the patch stays mono. A gain between it and the voice sum sets it 20 dB under the sine's level.

```calmsynth
load "patches/modern 808s/Sine 808 CL.calmsynth"
insert "white noise" beside WT1
setting noise1 stereo off
insert gain between 12
rename gain1 "noise level"
set "noise level" dB -20
```

Played now, before the clipper, it is a sine with a steady hiss over it.

## 2. The clipper

The hard clipper after the voice sum, driven 20 dB, clips the sine nearly to a square: its 3rd harmonic 11 dB under the fundamental, its 5th 20, as Square 808 has them. And it gates the noise. Measured by taking the same patch without noise from it, so that what is left is what the noise adds, and folding that by the phase of the note: where the sine is at its peaks the noise is 32 to 44 dB down; through the zero crossings it passes whole. What is left of it is 22 dB under the note, all above 1 kHz, its centroid near 11 kHz, so it plays on any speaker: through the 100 Hz high pass the patch loses 7 LU.

A gain after the clipper sets the patch's loudness.

```calmsynth
insert "hard clipper" before master audio
rename distortion1 clip
set clip drive 20
insert gain before master audio
rename gain1 output
set output dB -14
```

## 3. The noise macro

The noise macro raises the noise by up to 12 dB. As it rises the bursts widen: at 10 dB louder the noise is 15 dB down a sixteenth of a cycle either side of a peak, where at 20 dB under the sine it was 34 dB down, so the gaps between the bursts close and the grit becomes a rasp.

```calmsynth
insert macro free
rename "free macro1" noise
setting noise macro 4
modulate noise value "noise level" dB 0 12
save "patches/modern 808s/Noise Clipped 808 CL.calmsynth"
```

## 4. The family

### 4.1. Noise Clipped 808 Soft

A soft clipper, tanh, in place of the hard one, and driven 12 dB rather than 20. It only rounds the sine's peaks, its 3rd harmonic 23 dB under the fundamental and its 5th 44, and it squeezes the noise far less: at the peaks the noise is only 7.5 dB down, not 32 to 44. The noise is no longer cut into bursts but swells and dips twice a cycle, a hiss that pulses with the note over a rounder body. Through the 100 Hz high pass it loses 12.8 LU, nearer the tube's 11.

```calmsynth
load "patches/modern 808s/Noise Clipped 808 CL.calmsynth"
setting clip shape soft
set clip drive 12
set output dB -10
save "patches/modern 808s/Noise Clipped 808 Soft CL.calmsynth"
```

### 4.2. Noise Clipped 808 Pink

Pink noise, falling 3 dB an octave, raised 8 dB: the same gating, but the noise's centroid falls from 11 kHz to 2.4 kHz. A darker, chesty crackle, less hiss.

```calmsynth
load "patches/modern 808s/Noise Clipped 808 CL.calmsynth"
setting noise1 colour pink
set "noise level" dB -12
save "patches/modern 808s/Noise Clipped 808 Pink CL.calmsynth"
```

### 4.3. Noise Clipped 808 Rasp

The noise 10 dB louder, so it is only 12 dB under the note: the bursts nearly meet, and the note is half tone, half rasp. Through the 100 Hz high pass it loses 4.4 LU.

```calmsynth
load "patches/modern 808s/Noise Clipped 808 CL.calmsynth"
set "noise level" dB -10
set output dB -14.5
save "patches/modern 808s/Noise Clipped 808 Rasp CL.calmsynth"
```
