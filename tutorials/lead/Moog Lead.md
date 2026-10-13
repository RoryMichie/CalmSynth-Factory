# Moog Lead

The Minimoog's lead is the same instrument as its bass, played an octave or two higher: oscillators into a four-pole ladder low pass, a contour that opens it at each note, and one voice that glides from key to key. What makes it a lead is what happens over a held note. The filter does not close all the way, so the note keeps an edge; a third oscillator, slowed down to a few hertz, wobbles the pitch as vibrato; and the oscillators drift against one another as the Minimoog's did, so no two notes are quite alike. This tutorial builds that from a saw straight into the voice sum.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1. A lead holds its notes, so the sustain is high, 0.8, and the decay from full to it gives each note a slightly louder front. The release of 0.15 seconds lets a phrase breathe without smearing one note into the next.

```calmsynth
new "Moog Lead.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" decay 0.4
set "amp env" sustain 0.8
set "amp env" release 0.15
```

## 2. The ladder filter

The 24 dB ladder low pass is the Minimoog's filter. For a lead its cutoff sits higher than for a bass, at 1100 Hz, and its key tracking is 0.5, the Minimoog's keyboard control switch at its middle setting: an octave up the keyboard opens the filter half an octave, so high notes are not dulled and low ones not shrill. A Q of 2.5 is the Minimoog's emphasis turned a little past halfway, a clear peak at the cutoff that the contour will sweep. The drive of 6 dB pushes the oscillators into the ladder as a Minimoog's mixer turned up does, rounding the peaks.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 1100
set filter Q 2.5
setting filter "key tracking" 0.5
set filter drive 6
```

## 3. The contour

A second envelope opens the cutoff by up to 3000 Hz at each note. Its decay is exponential, 1.2 seconds to fall 60 dB, but it falls only to a sustain of 0.25, so a held note keeps the filter 750 Hz above its cutoff: the note blooms and then settles with an edge left on it. An attack of 10 milliseconds softens the very front, so the sweep is heard as a vowel opening and not as a click.

```calmsynth
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 3000
rename mod2 "contour depth"
set "filter env" attack 0.01
setting "filter env" "decay shape" exponential
set "filter env" decay 1.2
set "filter env" sustain 0.25
set "filter env" release 0.2
```

The Minimoog had no velocity, but a player of a keyboard expects it, so the note's velocity adds up to 2500 Hz to how far the contour opens the filter. A soft note blooms a little and a hard one a lot.

```calmsynth
modulate note velocity "contour depth" maximum 0 2500
```

## 4. Three oscillators

The Minimoog has three oscillators. Two saws at the same pitch, the second seven cents sharp, beat slowly against each other and thicken the note; a third saw an octave down gives the lead its floor. Insert two saws beside VA1, so they go into the filter too.

```calmsynth
insert saw beside VA1
insert saw beside VA1
set VA2 pitch 0.07
set VA3 pitch -12
```

## 5. Drift

An analog oscillator never holds quite still. A Lorenz module wanders smoothly without ever repeating; set per voice, each note wanders its own way. At a speed of 0.3 it swings from one side to the other every few seconds, and connected to the second oscillator's pitch by 8 cents either way, the beat between the two saws speeds up and slows down through a held note instead of ticking at one rate.

```calmsynth
insert lorenz free
rename "free Lorenz1" drift
voicing drift per-voice
set drift speed 0.3
modulate drift x VA2 pitch -0.08 0.08
```

## 6. Vibrato

A Minimoog player gets vibrato by switching the third oscillator to a low range and turning up the modulation wheel. Here a sine inserted free is the slow oscillator, at 5.5 Hz, and a gain is the wheel: the sine goes into the gain's audio, and the gain's audio into all three oscillators' pitches by 0.4 semitones either way. The gain's amplitude rests at 1, so for now the vibrato is full; the macro in section 8 will multiply it from nothing.

```calmsynth
insert sine free
rename "free VA1" "vibrato lfo"
set "vibrato lfo" frequency 5.5
insert gain free
rename "free gain1" vibrato
connect "vibrato lfo" audio vibrato audio
modulate vibrato audio VA1 pitch -0.4 0.4
modulate vibrato audio VA2 pitch -0.4 0.4
modulate vibrato audio VA3 pitch -0.4 0.4
```

## 7. One voice, gliding

A Minimoog plays one note at a time. Mono with glide keeps a stack of the keys held: a key played while another is held slides to its pitch in 60 milliseconds and does not start the envelopes again, so a legato phrase is one long gesture, and a detached one starts each note afresh.

```calmsynth
mono glide
glide time 0.06
```

## 8. An echo, and the macros

A short echo after the voice sum, at a dotted eighth at 120 and mixed low, puts the lead in a space without washing it out. Its high cut of 4000 Hz keeps the repeats behind the dry note.

```calmsynth
insert echo before master audio
rename echo1 echo
set echo mix 0.12
set echo feedback -8
set echo "high cut" 4000
set "voice sum" dB -4
```

Four macros. Cutoff, the first, opens the filter by up to 4000 Hz, the knob a Minimoog player rides through a solo. Vibrato multiplies the vibrato gain's amplitude from 0 to 1, so at 0 there is none. Emphasis raises the Q by up to 6, towards the ladder's whistle. Echo raises the echo's mix by up to 0.35.

```calmsynth
insert macro free
rename "free macro1" cutoff
modulate cutoff value filter cutoff 0 4000
insert macro free
rename "free macro1" "vibrato amount"
setting "vibrato amount" macro 2
modulate "vibrato amount" value vibrato amplitude 0 1
insert macro free
rename "free macro1" emphasis
setting emphasis macro 3
modulate emphasis value filter Q 0 6
insert macro free
rename "free macro1" "echo amount"
setting "echo amount" macro 4
modulate "echo amount" value echo mix 0 0.35
save "patches/lead/Moog Lead CL.calmsynth"
```

## 9. The family

Each of these starts from Moog Lead and changes one thing.

### 9.1. Moog Lead Fifths

With the third oscillator a fifth above the first instead of an octave below, every note is a power chord, the Minimoog lead of progressive rock.

```calmsynth
load "patches/lead/Moog Lead CL.calmsynth"
set VA3 pitch 7
save "patches/lead/Moog Lead Fifths CL.calmsynth"
```

### 9.2. Moog Lead Whistle

With the emphasis near the ladder's limit and the cutoff lower, the filter's own ringing is heard as a second, whistling voice that the contour sweeps up and down through every note.

```calmsynth
load "patches/lead/Moog Lead CL.calmsynth"
set filter Q 9
set filter cutoff 700
save "patches/lead/Moog Lead Whistle CL.calmsynth"
```

### 9.3. Moog Lead Flute

With all three oscillators triangles, which have only odd harmonics and those faint, and the octave below taken up to the note, the lead becomes the soft, hollow Minimoog flute.

```calmsynth
load "patches/lead/Moog Lead CL.calmsynth"
setting VA1 shape triangle
setting VA2 shape triangle
setting VA3 shape triangle
set VA3 pitch 12
save "patches/lead/Moog Lead Flute CL.calmsynth"
```

### 9.4. Moog Lead Driven

With the ladder driven 18 dB, the oscillators overload the filter's input, thickening every note and squashing the contour's bloom into a growl. The ladder divides its output by the drive it multiplies its input by, so a loud signal driven hard comes out quieter, and the voice sum's dB goes up to keep the patch as loud as the rest.

```calmsynth
load "patches/lead/Moog Lead CL.calmsynth"
set filter drive 18
set "voice sum" dB 4.5
save "patches/lead/Moog Lead Driven CL.calmsynth"
```
