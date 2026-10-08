# NES Triangle Bass

The NES's bass channel is a triangle wave, and not a smooth one: the chip steps through 32 levels a cycle, down from 15 to 0 and back up, a staircase of sixteen steps each way. The steps put a faint buzz of high harmonics over the triangle's round tone, which is how a NES bass line cuts through a television's speaker. The channel has no volume control at all, only on and off, so its notes are as loud as each other and end by being cut, not by fading. The staircase, made by formula, is the idea of this tutorial; a pitch drop at each note's start, the NES's bass drum, is the second.

## 1. The staircase

Replace the saw with a wavetable oscillator and write one frame by a wave formula. `floor(x * 32)` is which of the 32 steps the sample is in, 0 to 31; the first sixteen count down from 15 and the last sixteen up from 0, as the chip's sequencer does; dividing by 7.5 and taking 1 away puts the levels between -1 and 1.

```calmsynth
new "NES Triangle Bass.calmsynth"
replace VA1 wavetable
rename WT1 triangle
table wave triangle "if(floor(x * 32) < 16, 15 - floor(x * 32), floor(x * 32) - 16) / 7.5 - 1"
table rename triangle "NES triangle"
setting triangle quality aliased
```

The quality, aliased, keeps every harmonic of the steps at every pitch, so the steps are as sharp at the top of the keyboard as at the bottom, folding back as the NES's do. A smooth triangle's harmonics fall 12 dB an octave; the staircase adds, about 30 dB below the fundamental, a set of harmonics around the 31st and 33rd, which move with the note: the buzz.

## 2. On and off

With no volume control on the chip, the envelope is a gate: full at once, held, and cut off as the key comes up. A release of 10 milliseconds is short enough to be heard as a cut and long enough not to click.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.001
set "amp env" decay 0.15
set "amp env" sustain 1
set "amp env" release 0.01
mono retrigger
set "voice sum" dB 0
```

The patch is mono: one channel, one note.

## 3. The drop

NES composers often began a bass note with the triangle's pitch thrown up and falling within a few hundredths of a second, which the ear takes as a thump. An envelope with an instant attack, an exponential decay of 0.05 seconds, and no sustain adds to the triangle's pitch through a modulation renamed "drop depth". Its maximum starts at 0, so the thump is the second macro's to add.

```calmsynth
insert envelope free
rename "free env1" "drop env"
set "drop env" attack 0
setting "drop env" "decay shape" exponential
set "drop env" decay 0.05
set "drop env" sustain 0
set "drop env" release 0.01
modulate "drop env" level triangle pitch 0 0
rename mod2 "drop depth"
```

## 4. Macros

The first macro, "staccato", takes the sustain down to 0, so a held note is cut after its decay of 0.15 seconds. The decay's halfway at 0.9 keeps the note nearly full until late in that time and then drops it, the way the NES's linear counter cut its triangle short after a set number of frames. The second, "thump", adds up to 24 semitones to the drop depth: two octaves falling in fifty milliseconds at its top.

```calmsynth
set "amp env" "decay halfway" 0.9
insert macro free
rename "free macro1" staccato
modulate staccato value "amp env" sustain 0 -1
insert macro free
rename "free macro1" thump
setting thump macro 2
modulate thump value "drop depth" maximum 0 24
save "patches/bass/NES Triangle Bass CL.calmsynth"
```

## 5. The family

### 5.1. NES Triangle Kick

The triangle with its drop at three octaves and its note a short blip is the NES's bass drum. Its pitch is set down an octave and a fifth, so at C3 it falls to about 49 Hz, and its sustain is 0, so a hit lasts 0.18 seconds whatever is held. A sustain of 0 leaves the staccato macro nothing to do, so it is removed, and a macro of the same number, "length", lengthens the hit by up to 0.3 seconds instead.

```calmsynth
load "patches/bass/NES Triangle Bass CL.calmsynth"
set triangle pitch -17
set "drop depth" maximum 36
set "drop env" decay 0.12
set "amp env" sustain 0
set "amp env" decay 0.18
remove staccato
insert macro free
rename "free macro1" length
modulate length value "amp env" decay 0 0.3
set "voice sum" dB 6
save "patches/drum/NES Triangle Kick CL.calmsynth"
```

### 5.2. NES Triangle Tom

A slower fall over one octave, from a higher pitch, is a tom; played up and down the keyboard it is a set of them. As with the kick, the staccato macro gives way to "length", here up to half a second more.

```calmsynth
load "patches/bass/NES Triangle Bass CL.calmsynth"
set triangle pitch -5
set "drop depth" maximum 12
set "drop env" decay 0.3
set "amp env" sustain 0
set "amp env" decay 0.3
remove staccato
insert macro free
rename "free macro1" length
modulate length value "amp env" decay 0 0.5
set "voice sum" dB 3
save "patches/drum/NES Triangle Tom CL.calmsynth"
```

### 5.3. NES Triangle Slide

A NES bass line often slides between its notes. Mono with glide joins notes played legato by a glide of 60 milliseconds.

```calmsynth
load "patches/bass/NES Triangle Bass CL.calmsynth"
mono glide
glide time 0.06
save "patches/bass/NES Triangle Slide CL.calmsynth"
```
