# SID PWM Bass

The Commodore 64's sound chip, the SID, has a pulse wave whose width is a 12-bit number the program may change at any moment. Its composers changed it all the time: a bass line on a C64 is a pulse whose width sweeps slowly back and forth under each note, so the tone is never still, then passes through the SID's resonant 12 dB filter. Pulse-width modulation, PWM, is the one idea here; the filter envelope behind it is the Moog Bass's, made smaller.

## 1. A table of pulse widths

A pulse whose width changes is a wavetable whose frames are pulses of every width. Replace the saw with a wavetable oscillator and write 64 frames by a wave formula: the width runs from 0.5 at the first frame, a square, down to 0.05 at the last, as z runs from 0 to 1. As in NES Pulse Lead, the last term takes away the pulse's average, so every frame is centred.

```calmsynth
new "SID PWM Bass.calmsynth"
replace VA1 wavetable
rename WT1 pulse
table wave pulse "if(x < 0.5 - 0.45 * z, 1, -1) - (2 * (0.5 - 0.45 * z) - 1)" --frames 1-64
table rename pulse "SID pulse widths"
```

Unlike the NES, the SID's oscillators run at about a megahertz, so its pulse is far less aliased; the oscillator's quality is left where it starts, which keeps only the harmonics below the top of the hearing. Its interpolation, spectral, moves smoothly from frame to frame, and with 64 frames each step is a width only 0.007 of a cycle different from the last, so a sweep across them is heard as one continuous change, as the SID's fine steps are.

## 2. The sweep

A triangle LFO moves the frame. Inserted free it is an LFO; made per voice and restarting with every note, each note's sweep begins in the same place, as a C64 driver sets the width afresh at each note. At 1.2 Hz and moving the frame from 0 to 0.8, the width swings between 0.5 and 0.14 and back a little faster than once a second. Rename the modulation "pwm depth"; a macro moves it later.

```calmsynth
insert triangle free
rename "free VA1" sweep
voicing sweep per-voice
setting sweep retrigger "every note"
set sweep frequency 1.2
modulate sweep audio pulse frame 0 0.8
rename mod1 "pwm depth"
```

The sweep is heard as a slow phasing, a hollow tone that thins and fills again: as the width narrows, the gaps in the pulse's spectrum, at every harmonic whose number is a multiple of one over the width, slide down through the harmonics.

## 3. The SID's filter

The SID's filter is a 12 dB state-variable filter. Insert a low pass before the voice sum's audio, at 500 Hz, with a Q of 2 for the slight peak the SID's resonance gives at its lower settings. An envelope adds up to 1800 Hz to its cutoff at each note's start and falls exponentially to nothing over 0.35 seconds, so each note has a short bright front.

```calmsynth
insert "low pass" before "voice sum" audio
rename filter1 filter
set filter cutoff 500
set filter Q 2
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 1800
rename mod1 "contour depth"
setting "filter env" "decay shape" exponential
set "filter env" decay 0.35
set "filter env" sustain 0
```

## 4. Amplitude and playing

The SID's own envelope generator shapes the volume. A fast attack, a decay to 0.8, and a short release suit a bass line; mono with retriggering plays one note at a time, every note starting its envelopes afresh. The note's velocity adds up to 8 dB to the voice sum, so the line has accents.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.001
set "amp env" decay 0.25
set "amp env" sustain 0.8
set "amp env" release 0.04
mono retrigger
set "voice sum" dB -9.5
modulate note velocity "voice sum" dB 0 8
```

## 5. Macros

The first macro, "cutoff", opens the cutoff by up to 2500 Hz, from round to buzzing. The second, "pwm", deepens the sweep until it reaches the last frame, the narrowest pulse. The third, "rate", quickens the sweep by up to 5 Hz, from a slow phasing to a fast flutter.

```calmsynth
insert macro free
rename "free macro1" cutoff
modulate cutoff value filter cutoff 0 2500
insert macro free
rename "free macro1" pwm
setting pwm macro 2
modulate pwm value "pwm depth" maximum 0 0.2
insert macro free
rename "free macro1" rate
setting rate macro 3
modulate rate value sweep frequency 0 5
save "patches/bass/SID PWM Bass CL.calmsynth"
```

## 6. The family

### 6.1. SID Pulse Lead

The same voice played higher wants its filter open, a longer note, and a faster sweep. The cutoff follows the key at full tracking, so it stands at the same place among the harmonics on every note.

```calmsynth
load "patches/bass/SID PWM Bass CL.calmsynth"
set filter cutoff 2500
setting filter "key tracking" 1
set "amp env" decay 0.6
set "amp env" sustain 0.7
set "amp env" release 0.15
set sweep frequency 2.5
set "voice sum" dB -13
save "patches/lead/SID Pulse Lead CL.calmsynth"
```

### 6.2. SID Resonant Bass

With the resonance raised and the filter envelope opening further, the filter's fall sings over each note, the squelching end of the SID's filter.

```calmsynth
load "patches/bass/SID PWM Bass CL.calmsynth"
set filter Q 6
set "contour depth" maximum 3500
set "voice sum" dB -12.5
save "patches/bass/SID Resonant Bass CL.calmsynth"
```
