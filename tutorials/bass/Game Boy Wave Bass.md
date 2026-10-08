# Game Boy Wave Bass

The Game Boy's third sound channel plays a wave the program writes itself: 32 samples, each a number from 0 to 15, played over and over at the note's pitch. That is a wavetable of the smallest kind, one cycle of 32 steps on 16 levels. Composers filled it with sines for soft basses, saws for buzzing ones, and shapes of their own for organs and leads. Here four such waves are made by formula as four frames of one table, with a macro to choose among them.

## 1. Four waves of 32 steps

Each wave is a smooth shape read at 32 points and rounded to 16 levels. In each formula, `(floor(x * 32) + 0.5) / 32` is the middle of the step the sample is in, so the shape is held flat across each of the 32 steps; adding 1 and multiplying by 7.5 puts the shape's -1 to 1 on the levels 0 to 15, `round` takes the nearest level, and dividing by 7.5 and taking 1 away brings it back between -1 and 1.

Frame 1 is a sine; frame 2 a saw, falling across the cycle; frame 3 a soft square, a sine pushed into a tanh so that it flattens at the top and bottom; frame 4 an organ, a sine with its second and third harmonics at 0.6 and 0.3, divided by 1.6 to stay within the levels.

```calmsynth
new "Game Boy Wave Bass.calmsynth"
replace VA1 wavetable
rename WT1 wave
table wave wave "round((sin(tau * (floor(x * 32) + 0.5) / 32) + 1) * 7.5) / 7.5 - 1" --frames 1
table wave wave "round((1 - 2 * (floor(x * 32) + 0.5) / 32 + 1) * 7.5) / 7.5 - 1" --frames 2
table wave wave "round((tanh(3 * sin(tau * (floor(x * 32) + 0.5) / 32)) / tanh(3) + 1) * 7.5) / 7.5 - 1" --frames 3
table wave wave "round(((sin(tau * (floor(x * 32) + 0.5) / 32) + 0.6 * sin(2 * tau * (floor(x * 32) + 0.5) / 32) + 0.3 * sin(3 * tau * (floor(x * 32) + 0.5) / 32)) / 1.6 + 1) * 7.5) / 7.5 - 1" --frames 4
table rename wave "Game Boy waves"
setting wave quality aliased
setting wave interpolation "instant step"
```

The quality, aliased, keeps the steps sharp at every pitch, and the interpolation, instant step, lets the frame input choose one wave and never a blend. The steps are the sound: a 4-bit sine is a sine with a faint, high fizz above it, around its 31st and 33rd harmonics, where a smooth sine has nothing.

## 2. Gate and scoop

The wave channel has no volume envelope, only a length counter that cuts the note, so the amplitude envelope is a gate: on at once, held, and off as the key comes up.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.001
set "amp env" sustain 1
set "amp env" release 0.015
mono retrigger
```

Game Boy bass lines often slide up into their notes, the sound driver bending each note's first frames from below. A second envelope, its attack instant and its decay exponential over 0.08 seconds, adds to the wave's pitch through a modulation renamed "scoop depth". Its maximum, where the envelope starts, is 0 for now; the second macro takes it below 0, so the note starts flat and rises into tune.

```calmsynth
insert envelope free
rename "free env1" "scoop env"
set "scoop env" attack 0
setting "scoop env" "decay shape" exponential
set "scoop env" decay 0.08
set "scoop env" sustain 0
set "scoop env" release 0.015
modulate "scoop env" level wave pitch 0 0
rename mod2 "scoop depth"
set "voice sum" dB -5.5
modulate note velocity "voice sum" dB 0 6
```

## 3. Macros

The first macro, "wave", moves the frame through the four waves in four steps: sine, saw, soft square, organ. The second, "scoop", takes the scoop's start down to 7 semitones below the note, a fifth.

```calmsynth
insert macro free
rename "free macro1" waveform
modulate waveform value wave frame 0 1
rename mod3 "wave choice"
insert macro free
rename "free macro1" scoop
setting scoop macro 2
modulate scoop value "scoop depth" maximum 0 -7
save "patches/bass/Game Boy Wave Bass CL.calmsynth"
```

The macro is named "waveform" because the oscillator already has the name "wave", and its modulation is renamed "wave choice", as the family changes it.

## 4. The family

### 4.1. Game Boy Saw Bass

Frame 2, the saw, is the buzzing bass of the Game Boy's faster tracks; its steps make it rougher than any saw from an analog synthesizer.

```calmsynth
load "patches/bass/Game Boy Wave Bass CL.calmsynth"
set wave frame 0.34
set "wave choice" maximum 0.66
set "voice sum" dB -4.8
save "patches/bass/Game Boy Saw Bass CL.calmsynth"
```

The frame of 0.34 is past a third of the way, so the instant step is at frame 2; the wave choice's maximum of 0.66 lets the waveform macro step through the two waves after it and no further.

### 4.2. Game Boy Wave Lead

Frame 3, the soft square, with the scoop already in at 3 semitones, is a round lead that slides into each note. Its waveform macro steps back, through the saw to the sine.

```calmsynth
load "patches/bass/Game Boy Wave Bass CL.calmsynth"
set wave frame 0.67
set "wave choice" maximum -0.67
set "scoop depth" maximum -3
set "voice sum" dB -10
save "patches/lead/Game Boy Wave Lead CL.calmsynth"
```

### 4.3. Game Boy Organ

Frame 4 played as chords: the patch is made poly with eight voices, and the organ's held tone and its gate envelope suit sustained chords. Its waveform macro steps back through the other three waves to the sine.

```calmsynth
load "patches/bass/Game Boy Wave Bass CL.calmsynth"
set wave frame 1
set "wave choice" maximum -1
voices 8
set "voice sum" dB -12
save "patches/key/Game Boy Organ CL.calmsynth"
```
