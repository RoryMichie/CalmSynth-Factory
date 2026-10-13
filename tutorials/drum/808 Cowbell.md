# 808 Cowbell

The TR-808's cowbell is two oscillators at two pitches that are no simple interval apart, through a band pass, with a two-stage envelope: a quick fall from the strike, then a softer ring that dies more slowly. Nothing in it is a bell. What makes it sound metal is the interval, a ratio of 1.488, a little under a fifth, which the ear cannot hear as one note and so hears as a struck object. Here it is built from the starting patch, and set against a recording of the machine.

## 1. Two oscillators a strange interval apart

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The 808's two oscillators are the ones its cymbal and hats share, and the cowbell uses two of them. Read from the recording, they sit at 827 Hz and 555.8 Hz. The circuit's oscillators are often called squares, but the recording has strong even harmonics, the second harmonic of the lower oscillator only 1 dB under its first, which a square has none of; a saw has them, and two saws measured nearer the recording than two squares, 7.2 dB apart against 8.2 before the envelope below was set. With key tracking at 0 each plays its own frequency whatever key is played.

```calmsynth
new "808 Cowbell.calmsynth"
replace WT1 saw
rename VA1 high
setting high shape saw
setting high "key tracking" 0
set high frequency 827
insert saw beside high
rename VA1 low
setting low "key tracking" 0
set low frequency 555.8
```

The second oscillator is inserted beside the first, so both go into whatever comes next; it is named VA1 when made, as the first is no longer called that.

## 2. The band pass

The two saws together are a buzz. A band pass at 910 Hz, with a Q of 2.2, keeps the two fundamentals and the few harmonics near them and lets the rest fall away on either side, which turns the buzz into the clank of the cowbell.

```calmsynth
insert "band pass" before "voice sum" audio
rename filter1 band
set band cutoff 910
set band Q 2.2
```

## 3. The two-stage envelope

The recording falls 10 dB in its first 20 milliseconds and then only 10 more in the next 80: a strike, then a ring. An envelope playing one-shot does both. Its exponential decay of 0.08 seconds is the strike, falling towards a sustain of 0.09, 21 dB down; one-shot, it releases as soon as the decay has finished, and the release, exponential over 0.58 seconds, is the ring. How long the key is held does not matter.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0
set "amp env" sustain 0.09
setting "amp env" "decay shape" exponential
set "amp env" decay 0.08
setting "amp env" "release shape" exponential
set "amp env" release 0.58
setting "amp env" mode one-shot
modulate note velocity "voice sum" dB -12 0
```

The decay, sustain, release, and the band pass's cutoff and Q were fitted together to the recording, which brought the heard difference to 4.2 dB on average, much of what is left being where the recording is cut off at 0.2 seconds while the patch rings on. The note's velocity goes into the voice sum's dB, from -12 dB at the softest.

## 4. Room under the peak

The strike is far louder than the ring: in a pattern the cowbell's peaks stand 20 dB over its loudness, where a kick's stand 12, so turned up to sit beside the kick its first milliseconds would clip. A soft clipper after the voice sum rounds those peaks off, as the 808's own output stage does when it is pushed. With no drive of its own it leaves quiet sound as it is and bends only what comes near full scale; the voice sum's dB is how hard the cowbell is pushed into it, and a gain after it, at -4 dB, keeps even the hardest strike under -4 dB at the output.

```calmsynth
insert "soft clipper" before master audio
rename distortion1 limit
set limit drive 0
insert gain before master audio
rename gain1 output
set output dB -4
set "voice sum" dB 21.2
```

Pushed this far, the strike is 1 to 3 dB softer against the ring than in the recording, and the heard difference to it is 4.5 dB rather than 4.2.

## 5. Macros

Three macros: ring (macro 1), the length of the second stage; tone, the band pass moved up; and pitch, both oscillators raised together.

Ring lengthens the release from 0.58 to 2 seconds and raises the level the strike falls to from 21 dB down to 10, so the cowbell hangs and rings. Tone raises the band pass by up to 1500 Hz, so it passes the upper harmonics instead of the fundamentals and the bell turns thin and hard. Pitch raises the high oscillator by 414 Hz and the low by 278, both by half, a fifth, so the interval between them, and the metal, stays the same.

```calmsynth
insert macro free
rename "free macro1" ring
modulate ring value "amp env" release 0 1.4
modulate ring value "amp env" sustain 0 0.12
insert macro free
rename "free macro1" tone
setting tone macro 2
modulate tone value band cutoff 0 1500
insert macro free
rename "free macro1" pitch
setting pitch macro 3
modulate pitch value high frequency 0 414
modulate pitch value low frequency 0 278
save "patches/drum/808 Cowbell CL.calmsynth"
```

## 6. The family

Each of these starts from 808 Cowbell and changes a few things.

### 6.1. 808 Cowbell Low

Both oscillators down a fifth, to 551 and 370 Hz, and the band pass with them: a deeper, more hollow clank, nearer an agogô's low bell.

```calmsynth
load "patches/drum/808 Cowbell CL.calmsynth"
set high frequency 551
set low frequency 370
set band cutoff 610
set "voice sum" dB 22.2
save "patches/drum/808 Cowbell Low CL.calmsynth"
```

### 6.2. 808 Cowbell Square

The two oscillators as the 808 is usually described, squares: with no even harmonics the clank is hollower and more like a toy.

```calmsynth
load "patches/drum/808 Cowbell CL.calmsynth"
setting high shape square
setting low shape square
set "voice sum" dB 16.2
save "patches/drum/808 Cowbell Square CL.calmsynth"
```

### 6.3. 808 Cowbell Choked

No ring: the release as short as the strike, so the cowbell is a clipped tick, as when a hand is laid on a real one.

```calmsynth
load "patches/drum/808 Cowbell CL.calmsynth"
set "amp env" release 0.1
set "voice sum" dB 22
save "patches/drum/808 Cowbell Choked CL.calmsynth"
```
