# Warm Saw Pad

The warm analog pad of the Juno and the Oberheim is a stack of slightly detuned sawtooths through a gently resonant low-pass filter, faded in and out slowly, the filter itself swelling open a little as the note comes in. Its warmth is the filter keeping the saw's upper harmonics low; its life is the beating of the detuned copies and a filter that never quite stands still. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. The slow amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A pad fades in and fades out. An envelope multiplies the voice sum's amplitude from 0 to 1, as on any patch; what makes it a pad is the times. An attack of 0.8 seconds lets a chord bloom rather than strike, and a release of 2.5 seconds lets it hang after the keys come up, so one chord melts into the next.

```calmsynth
new "Warm Saw Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.8
set "amp env" decay 1
set "amp env" sustain 0.85
set "amp env" release 2.5
```

The decay to a sustain of 0.85 makes the top of the swell a little fuller than the held body, which is heard as the chord settling.

## 2. A saw of seven detuned copies

The VA oscillator plays one saw. The wavetable oscillator can play up to sixteen copies of its wave, each a little apart in pitch, which is the supersaw's and the string ensemble's thickness in one module. Replace VA1 with a wavetable oscillator (it is named WT1) and write a saw into its table by formula: each harmonic h at an amplitude of 1 / h, every phase 0. The table is named for what it is.

```calmsynth
replace VA1 wavetable
table harmonics WT1 "1 / h" --phase "0"
table rename WT1 "warm saw"
setting WT1 unison 7
setting WT1 "random phase" 1
set WT1 detune 0.25
```

Seven copies spread a quarter of a semitone from the middle to the outermost beat against each other at a few hertz, slow at the bottom of a chord and quicker at the top. A random phase for each copy at each note keeps every note from starting with the same click of seven saws in step; and the spread, at its rest of 1, sends the copies to different sides, so the pad is wide from the start.

## 3. The warm filter

The ladder's 12 dB low pass rolls the saw off gently, two poles rather than four, so the harmonics above the cutoff fade rather than vanish: that gentle slope is much of what makes a pad warm rather than muffled. A cutoff of 900 Hz keeps the body of a chord in the middle of the keyboard and darkens the top, and a Q of 0.9 adds the faintest lift at the cutoff without a whistle.

```calmsynth
insert "ladder low pass 12 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 900
set filter Q 0.9
```

## 4. The filter's swell

A second envelope adds up to 1500 Hz to the cutoff. Its attack, 1.5 seconds, is longer than the amplitude's, so the chord fades in dark and brightens as it reaches full level; its decay of 3 seconds lets it close again to 30 percent of the way, 1350 Hz, while the chord is held. That brightening after the fade-in is the pad's swell, and why it seems to breathe in.

```calmsynth
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 1500
rename mod2 "swell depth"
set "filter env" attack 1.5
set "filter env" decay 3
set "filter env" sustain 0.3
set "filter env" release 2.5
```

A pad is often played soft and loud in one passage. The velocity adds up to 600 Hz to the cutoff, so a harder chord is brighter as well as louder.

```calmsynth
modulate note velocity filter cutoff 0 600
rename mod2 "velocity depth"
```

## 5. Chorus and room

A chorus after the voice sum is the Juno's ensemble: two copies of the whole sound, each on a delay that swings slowly, so the pad shimmers and widens. A reverb after it gives it a room. The reverb's mix is kept low, 0.15, so the patch is dry enough to mix; the space macro below brings more.

```calmsynth
insert chorus before master audio
set chorus1 mix 0.4
insert reverb before master audio
set reverb1 mix 0.15
set reverb1 decay 4
set "voice sum" dB -6.5
```

Seven saws and four notes add up to a lot of level, so the voice sum's dB brings the patch down to the library's loudness.

## 6. Drift

A slow sine, inserted free, moves the cutoff 150 Hz either way once every seven seconds or so. It is global, so every note drifts together, as a whole analog pad does when its filter is nudged.

```calmsynth
insert sine free
rename "free VA1" drift
set drift frequency 0.14
modulate drift audio filter cutoff -150 150
rename mod2 "drift depth"
```

## 7. Macros

Four macros reach the gestures a pad wants. Brightness, the main one, opens the filter up to 3000 Hz more. Drift deepens the slow filter movement, by moving the drift's own modulation, and quickens it to about one sway every two and a half seconds. Swell lengthens both envelopes' attacks, from the patch's bloom to a slow rise over several seconds. Space brings in the reverb and lengthens it, and lowers the voice sum as it does, since a long reverb under a held chord piles up level of its own: the patch grows more distant rather than louder.

```calmsynth
insert macro free
rename "free macro1" brightness
modulate brightness value filter cutoff 0 3000
insert macro free
rename "free macro1" "drift amount"
setting "drift amount" macro 2
modulate "drift amount" value "drift depth" minimum 0 -500
modulate "drift amount" value "drift depth" maximum 0 500
modulate "drift amount" value drift frequency 0 0.3
insert macro free
rename "free macro1" swell
setting swell macro 3
modulate swell value "amp env" attack 0 3
modulate swell value "filter env" attack 0 4
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
modulate space value reverb1 decay 0 6
modulate space value "voice sum" dB 0 -5
save "patches/pad/Warm Saw Pad CL.calmsynth"
```

## 8. The family

Each of these starts from Warm Saw Pad and changes one thing or a few.

### 8.1. Warm Square Pad

A square has only the odd harmonics, which makes it hollower and woodier than the saw; through the same filter it is the darker, reedier pad of an old polysynth's second patch.

```calmsynth
load "patches/pad/Warm Saw Pad CL.calmsynth"
table harmonics WT1 "if(h % 2 == 1, 1 / h, 0)" --phase "0"
table rename WT1 "warm square"
set "voice sum" dB -5.5
save "patches/pad/Warm Square Pad CL.calmsynth"
```

### 8.2. Warm Saw Pad Slow

With the attacks at 3 and 5 seconds and the releases at 5, the pad rises under a passage and lingers after it: the swell is heard as its own event.

```calmsynth
load "patches/pad/Warm Saw Pad CL.calmsynth"
set "amp env" attack 3
set "filter env" attack 5
set "amp env" release 5
set "filter env" release 5
save "patches/pad/Warm Saw Pad Slow CL.calmsynth"
```

### 8.3. Warm Saw Pad Dark

With the cutoff at 350 Hz and the swell opening it only 600, the pad sits underneath everything, a bed rather than a part.

```calmsynth
load "patches/pad/Warm Saw Pad CL.calmsynth"
set filter cutoff 350
set "swell depth" maximum 600
set "voice sum" dB -6.5
save "patches/pad/Warm Saw Pad Dark CL.calmsynth"
```

### 8.4. Warm Saw Pad Wide

Twelve copies spread half a semitone apart are the supersaw's thickness under the same filter: the beating becomes a wash, and the chord fills the stereo field.

```calmsynth
load "patches/pad/Warm Saw Pad CL.calmsynth"
setting WT1 unison 12
set WT1 detune 0.5
set "voice sum" dB -7.5
save "patches/pad/Warm Saw Pad Wide CL.calmsynth"
```
