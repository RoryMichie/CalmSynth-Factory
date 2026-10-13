# NES Noise Drums

The NES's drums are mostly its noise channel. It is a shift register clocked at one of sixteen rates, giving out one bit a clock: on or off, at random. The rate is the noise's "pitch": clocked fast it is a hiss, clocked slowly a rumbling crackle, each value held until the next. The register has two modes. In the long mode its pattern takes 32,767 clocks to repeat and is heard as noise; in the short mode it repeats every 93, and is heard as a metallic, buzzing tone. Both are built here: the long mode from a sample and hold and a bit crusher, the short mode from a wavetable of 93 random steps.

## 1. The clock

A sample and hold with its source random draws a new value at random at its rate and holds it until the next: that is the shift register, values held for a clock each. Replace the starting oscillator, WT1, with one, make it per voice so each hit is its own, and set its key tracking to 1, so the keyboard sets its rate as it sets an oscillator's pitch. Its pitch of 76 semitones puts the rate, at C3, at about 11 kHz, a snare's hiss; every key up or down changes the rate by a semitone, so the keyboard plays the noise's pitches as the NES's sixteen rates do, only finer.

```calmsynth
new "NES Noise Drums.calmsynth"
replace WT1 "sample and hold"
rename S&H1 "noise clock"
voicing "noise clock" per-voice
setting "noise clock" "key tracking" 1
setting "noise clock" retrigger "every note"
set "noise clock" pitch 76
```

## 2. One bit

The NES's noise is one bit, on or off. A bit crusher before the voice sum at 1 bit rounds every value to -1, 0, or 1, the coarsest grid it has: the held values lose their shades and become a few hard levels, and the noise is as harsh and grainy as the console's. The console's output has a low-pass filter at about 14 kHz, which rounds the very top of every step; a low pass after the voice sum at 14 kHz does the same, and keeps the steps' sharpest edges from peaking between samples.

```calmsynth
insert "bit crusher" before "voice sum" audio
rename crush1 "one bit"
set "one bit" bits 1
insert "low pass" before master audio
rename filter1 "output filter"
set "output filter" cutoff 14000
```

## 3. The hit

A drum is a hit, the same length however long the key is held, so the amplitude envelope is one-shot: it rises at once, falls over its decay, and then releases, whatever the key does. The decay is exponential, 0.2 seconds to fall 60 dB, so most of the snare is in its first fifty milliseconds. A second envelope adds 12 semitones to the clock's pitch at the hit's start and falls away in a tenth of a second, so each hit starts brighter and darkens, as NES sound drivers swept the noise rate down over a snare.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" mode one-shot
set "amp env" attack 0
setting "amp env" "decay shape" exponential
set "amp env" decay 0.2
set "amp env" sustain 0
set "amp env" release 0.01
insert envelope free
rename "free env1" "sweep env"
set "sweep env" attack 0
setting "sweep env" "decay shape" exponential
set "sweep env" decay 0.1
set "sweep env" sustain 0
set "sweep env" release 0.01
modulate "sweep env" level "noise clock" pitch 0 12
rename mod2 "sweep depth"
set "voice sum" dB -3
modulate note velocity "voice sum" dB 0 10
```

The velocity adds up to 10 dB, so a drum part has accents and ghost notes, as the NES's volume column gave it.

## 4. Macros

The first macro, "rate", adds up to 24 semitones to the clock, from a snare's hiss up to a hat's. The second, "length", adds up to 0.6 seconds to the decay. The third, "snap", deepens the sweep by up to two octaves more, so the hit starts far brighter and drops, a sharper crack.

```calmsynth
insert macro free
rename "free macro1" rate
modulate rate value "noise clock" pitch 0 24
insert macro free
rename "free macro1" length
setting length macro 2
modulate length value "amp env" decay 0 0.6
insert macro free
rename "free macro1" snap
setting snap macro 3
modulate snap value "sweep depth" maximum 0 24
save "patches/drum/NES Noise Snare CL.calmsynth"
```

## 5. The family

### 5.1. NES Noise Hat

The clock 4 semitones faster, about 15 kHz at C3, so the noise reaches nearly to the top of the hearing, and a decay of 0.07 seconds: a closed hat. Up here the clock is near the sample rate, where a faster one changes nothing heard, so the rate and snap macros are removed, and a macro named "tone" takes the output filter down from 14 kHz to 3 kHz in their place, from a bright hiss to a dull tick.

```calmsynth
load "patches/drum/NES Noise Snare CL.calmsynth"
set "noise clock" pitch 80
set "amp env" decay 0.07
set "voice sum" dB -2
remove rate
remove snap
insert macro free
rename "free macro1" tone
modulate tone value "output filter" cutoff 0 -11000
save "patches/drum/NES Noise Hat CL.calmsynth"
```

### 5.2. NES Open Hat

The hat with a decay of 0.4 seconds rings on between beats. Its macros are the closed hat's: tone and length.

```calmsynth
load "patches/drum/NES Noise Snare CL.calmsynth"
set "noise clock" pitch 80
set "amp env" decay 0.4
set "voice sum" dB -3
remove rate
remove snap
insert macro free
rename "free macro1" tone
modulate tone value "output filter" cutoff 0 -11000
save "patches/drum/NES Open Hat CL.calmsynth"
```

### 5.3. NES Noise Crash

A crash is long, and as it fades the NES's drivers lowered its rate, so the noise rumbles off. The decay is 1.5 seconds and the sweep envelope's fall a full second, from 12 semitones above a clock of 70.

```calmsynth
load "patches/drum/NES Noise Snare CL.calmsynth"
set "noise clock" pitch 70
set "amp env" decay 1.5
set "sweep env" decay 1
set "voice sum" dB -8
save "patches/drum/NES Noise Crash CL.calmsynth"
```

### 5.4. NES Metal Hat

The short mode. The register's pattern repeats every 93 clocks, so it is a wave with a period: one cycle of 93 random steps. A wavetable oscillator replaces the clock, keeping its connections, its table one frame of 93 steps, each 1 or -1 by a hash of its number: `floor(x * 93)` is the step, and the sine of it times a large number, its fraction taken, is a number that looks random but is the same every time. Played aliased, the steps fold back as the console's do. Its pitch of 36 semitones puts the 93-step cycle at about 1 kHz at C3, a buzzing metallic ring, the NES's cymbal and metallic hat. Its macros are the hats': tone and length.

```calmsynth
load "patches/drum/NES Noise Snare CL.calmsynth"
replace "noise clock" wavetable
rename "noise clock" "short noise"
table wave "short noise" "if(frac(sin(floor(x * 93) * 12.9898) * 43758.5453) < 0.5, -1, 1)"
table rename "short noise" "NES short noise"
setting "short noise" quality aliased
set "short noise" pitch 36
set "amp env" decay 0.15
set "voice sum" dB -3
remove rate
remove snap
insert macro free
rename "free macro1" tone
modulate tone value "output filter" cutoff 0 -11000
save "patches/drum/NES Metal Hat CL.calmsynth"
```
