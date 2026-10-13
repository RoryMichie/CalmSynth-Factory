# Analog Morph Lead

The four waves of an analog synthesizer, sine, triangle, saw, and square, are four frames of one wavetable, and the frame input slides between them. A lead that starts each note on the saw and settles toward the triangle has a bright front and a soft body, the way a filter envelope gives one, but done by the shape of the wave itself. This tutorial writes the four shapes with the wavetable editor's harmonic formula, at one loudness, so the slide between them is heard as a change of colour and not of level.

## 1. A wavetable oscillator

The starting patch is a wavetable oscillator, WT1, into the voice sum. A new one plays a table of one frame, a sine.

```calmsynth
new "Analog Morph Lead.calmsynth"
```

## 2. The four shapes, by harmonic formula

A frame is up to 1024 harmonics, each an amplitude, where 1 is a sine of full scale, and a phase in cycles. The harmonic formula gives every harmonic's amplitude from `h`, its number; the phase formula `0` puts every harmonic in sine phase. Each formula below is written on one frame, named by `--frames`, and a frame past the table's end is made.

* The sine is the first harmonic alone: `h == 1` is 1 there and 0 everywhere else.
* The triangle has the odd harmonics, falling as one over h squared, every other one turned over: `8 / (pi * h) ^ 2`, with `(-1) ^ ((h - 1) / 2)` giving the signs.
* The saw has every harmonic, falling as one over h: `2 / (pi * h)`.
* The square has the odd harmonics, falling as one over h: `4 / (pi * h)`.

Written so, at full scale, the square is twice as powerful as the triangle, about 3 dB louder than the saw and the sine. A morph between them would swell as it went. So each is scaled to the sine's power, an RMS of 0.707: the triangle and the saw, each with an RMS of 0.577, by the square root of 1.5; the square, with an RMS of 1, by the square root of 0.5.

```calmsynth
table harmonics WT1 "h == 1" --phase 0 --frames 1
table harmonics WT1 "if(h % 2 == 1, sqrt(1.5) * 8 / (pi * h) ^ 2 * (-1) ^ ((h - 1) / 2), 0)" --phase 0 --frames 2
table harmonics WT1 "sqrt(1.5) * 2 / (pi * h)" --phase 0 --frames 3
table harmonics WT1 "if(h % 2 == 1, sqrt(0.5) * 4 / (pi * h), 0)" --phase 0 --frames 4
table rename WT1 "Analog Shapes"
table save WT1 "wavetables/Analog Shapes.wav"
table show WT1
```

`table show` reads each frame: all four at an RMS of 0.707, with brightnesses (the mean harmonic by power) of 1 for the sine, 1.04 for the triangle, 3.3 for the square, and 4.6 for the saw. The triangle's `if` matters: a comparison used as a factor would ask for -1 to a power that is not whole at the even harmonics, which is no number, and the formula would be refused.

The frame input runs from 0 at the first frame to 1 at the last, so with four frames the sine is at 0, the triangle at 0.333, the saw at 0.667, and the square at 1. Between two frames the oscillator crossfades the two waves (its interpolation, crossfade), so the way from triangle to saw grows the even harmonics in and brightens the odd ones. The triangle's 3rd, 7th, 11th, and every fourth harmonic on are upside down against the saw's, so each passes through nothing on the way, the 3rd three tenths of the way from triangle to saw and the higher ones sooner, before rising to the saw's level.

## 3. The amplitude envelope

An envelope multiplies the voice sum's amplitude from 0 to 1. A short attack and a sustain a little under the peak suit a lead; the release of 0.15 seconds lets a note end without a click.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.005
set "amp env" decay 0.4
set "amp env" sustain 0.8
set "amp env" release 0.15
```

## 4. The shape envelope

The frame rests at the triangle, 0.333. A second envelope adds up to 0.333 to it, so each note begins on the saw and falls back to the triangle over 0.6 seconds, with a sustain of 0. This is the patch's one idea: a contour of colour made by the wave's shape. Retriggering on glide makes the envelope start again at each note even when the notes are played legato.

```calmsynth
set WT1 frame 0.333
insert envelope free
rename "free env1" "shape env"
modulate "shape env" level WT1 frame 0 0.333
rename mod2 "shape depth"
set "shape env" decay 0.6
set "shape env" sustain 0
setting "shape env" "retrigger on glide" on
```

Measured at D4, the spectrum's centroid falls from about 450 Hz in the first 50 milliseconds to about 330 Hz at half a second, as the even harmonics leave and the odd ones dull.

## 5. A gentle low pass, mono, and glide

The saw's top harmonics are gentler through a low pass at 3 kHz, which keeps the front from buzzing without closing the sound. A lead is one note at a time, gliding 60 milliseconds between them.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 3000
mono glide
glide time 0.06
set "voice sum" dB -0.5
```

## 6. Vibrato and echo

A sine at 5.5 Hz, inserted free, is an LFO for all voices. Its modulation of the pitch starts at nothing, from 0 to 0 semitones; a macro widens it later. A short echo after the voice sum, mixed in at 0.12, gives the lead a little room.

```calmsynth
insert sine free
rename "free VA1" "vibrato lfo"
set "vibrato lfo" frequency 5.5
modulate "vibrato lfo" audio WT1 pitch 0 0
rename mod2 "vibrato depth"
insert echo before master audio
set echo1 time 0.3
set echo1 mix 0.12
```

## 7. Macros

* shape: moves the frame's rest from the triangle up through the saw to the square, adding 0 to 0.667. With the envelope on top the front of each note is pushed past the saw toward the square, so at the top the lead is hollow and reedy.
* brightness: opens the filter by up to 9 kHz.
* vibrato: widens the vibrato's modulation to a third of a semitone either way.
* echo: brings the echo's mix up by 0.3.

```calmsynth
insert macro free
rename "free macro1" shape
modulate shape value WT1 frame 0 0.667
insert macro free
rename "free macro1" brightness
setting brightness macro 2
modulate brightness value filter cutoff 0 9000
insert macro free
rename "free macro1" vibrato
setting vibrato macro 3
modulate vibrato value "vibrato depth" minimum 0 -0.33
modulate vibrato value "vibrato depth" maximum 0 0.33
insert macro free
rename "free macro1" echo
setting echo macro 4
modulate echo value echo1 mix 0 0.3
save "patches/lead/Analog Morph Lead CL.calmsynth"
```

## 8. The family

Each starts from Analog Morph Lead and changes one thing or a few.

### 8.1. Analog Morph Square Lead

The frame rests at the saw and the envelope's depth is turned to carry each note's front to the square, so the note starts hollow and woody and opens into the saw.

```calmsynth
load "patches/lead/Analog Morph Lead CL.calmsynth"
set WT1 frame 0.667
set "shape depth" maximum 0.333
set "voice sum" dB -1
save "patches/lead/Analog Morph Square Lead CL.calmsynth"
```

### 8.2. Analog Morph Sine Lead

The frame rests on the sine, and the envelope reaches only the triangle: a soft whistling lead with a breath of harmonics at the front of each note.

```calmsynth
load "patches/lead/Analog Morph Lead CL.calmsynth"
set WT1 frame 0
set "voice sum" dB -1
save "patches/lead/Analog Morph Sine Lead CL.calmsynth"
```

### 8.3. Analog Morph Pad

Polyphonic, with three detuned copies in the oscillator, a slow attack and release, and the frame moved by a slow LFO in place of the envelope, so held chords drift between triangle and saw.

```calmsynth
load "patches/lead/Analog Morph Lead CL.calmsynth"
voices 16
setting WT1 unison 3
set WT1 detune 0.15
set "amp env" attack 0.6
set "amp env" sustain 1
set "amp env" release 1.2
set "shape depth" maximum 0
insert sine free
rename "free VA1" drift
set drift frequency 0.15
modulate drift audio WT1 frame 0 0.333
set "voice sum" dB -8.5
save "patches/pad/Analog Morph Pad CL.calmsynth"
```
