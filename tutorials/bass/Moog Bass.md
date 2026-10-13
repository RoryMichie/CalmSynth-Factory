# Moog Bass

The Minimoog's bass is two sawtooth oscillators an octave apart through a four-pole low-pass ladder filter, its cutoff low and an envelope throwing it open at each note and letting it fall. That falling filter envelope is the whole idea: the note starts bright and closes to a round tone within half a second, so every note has a pluck at its front and a weight behind it. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The starting patch sounds as long as a key is held, at one level. An envelope on the voice sum's amplitude shapes each note. The amplitude rests at 0.25 and its connections multiply, so the envelope multiplies it from 0 to 1: silent before the note, full at the peak.

```calmsynth
new "Moog Bass.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" decay 0.6
set "amp env" sustain 0.6
set "amp env" release 0.08
```

The decay from full to a sustain of 0.6 gives the note a front a little louder than its body, and the short release ends it cleanly when the key comes up, as a bass line wants.

## 2. The ladder filter

The ladder low pass at 24 dB an octave is the Moog's filter. Put it before the voice sum's audio input, so the saw goes through it, and set its cutoff low, at 140 Hz, where only the bottom harmonics of a bass note pass. A Q of 1.6 gives a little resonance at the cutoff, the Moog's slight honk, without whistling.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 140
set filter Q 1.6
```

## 3. The falling filter envelope

A second envelope adds to the cutoff, from 0 to 2500 Hz: at the start of each note the cutoff is 2640 Hz, and as the envelope falls it closes back to 140. Its decay shape is exponential, so the 0.8 seconds is the time to fall 60 dB and most of the fall is in the first tenth of a second, which is what makes the pluck sound like a pluck. The sustain is 0, so the filter closes all the way however long the key is held.

```calmsynth
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 2500
rename mod2 "contour depth"
setting "filter env" "decay shape" exponential
set "filter env" decay 0.8
set "filter env" sustain 0
```

The modulation is a module of its own, here renamed "contour depth": its maximum is how far the envelope opens the filter, and a macro can move it.

## 4. The second oscillator

The Minimoog's bass has a second oscillator an octave down, the 16-foot under the 8-foot, which gives the note its floor. Insert a saw beside VA1, so it goes into the filter too, and set its pitch down 12 semitones. Pitching VA1 up by 0.08 semitones, eight cents, makes the two beat slowly against each other, as two analog oscillators do.

```calmsynth
insert saw beside VA1
set VA1 pitch 0.08
set VA2 pitch -12
```

## 5. Playing it as a bass

A bass line is one note at a time, and each note should start afresh, the filter envelope firing again even when one key is played before the last is let go. Mono with retriggering does that. The voice sum's dB sets the patch's loudness for browsing.

```calmsynth
mono retrigger
set "voice sum" dB -1.5
```

## 6. Macros

Three macros reach the gestures a player of a Moog bass reaches for: how far the filter opens (contour), how much it honks (resonance), and how long it takes to close (decay). Each adds to what it moves, so at 0 the patch is as built above.

```calmsynth
insert macro free
rename "free macro1" contour
modulate contour value "contour depth" maximum 0 4000
insert macro free
rename "free macro1" resonance
setting resonance macro 2
modulate resonance value filter Q 0 2
insert macro free
rename "free macro1" decay
setting decay macro 3
modulate decay value "filter env" decay 0 2
save "patches/bass/Moog Bass CL.calmsynth"
```

## 7. The family

Each of these starts from Moog Bass and changes one thing.

### 7.1. Moog Bass Pluck

With a sustain of 0 on the amplitude too, the note dies away with the filter, and the bass becomes a pluck that leaves room between notes.

```calmsynth
load "patches/bass/Moog Bass CL.calmsynth"
set "amp env" sustain 0
set "amp env" decay 0.5
set "voice sum" dB 1
save "patches/bass/Moog Bass Pluck CL.calmsynth"
```

### 7.2. Moog Bass Squelch

With the resonance near the filter's whistle and the envelope opening it further, the filter's fall is heard as a vowel moving, the acid end of the Moog.

```calmsynth
load "patches/bass/Moog Bass CL.calmsynth"
set filter Q 4
set "contour depth" maximum 4000
set "voice sum" dB -3
save "patches/bass/Moog Bass Squelch CL.calmsynth"
```

### 7.3. Moog Bass Round

With the lower oscillator a square, which has no even harmonics, and the envelope opening the filter only a little, the bass is round and sits under a mix rather than in front of it.

```calmsynth
load "patches/bass/Moog Bass CL.calmsynth"
setting VA2 shape square
set "contour depth" maximum 600
set filter Q 0.8
set "voice sum" dB 1
save "patches/bass/Moog Bass Round CL.calmsynth"
```

### 7.4. Moog Bass Driven

The ladder's drive, in dB, pushes the oscillators into the filter as an overdriven Minimoog's mixer does, thickening the note and rounding its pluck. The ladder keeps its level as it is driven harder, so the voice sum's dB goes up, not down, to keep the patch as loud as the rest.

```calmsynth
load "patches/bass/Moog Bass CL.calmsynth"
set filter drive 12
set "voice sum" dB 3.5
save "patches/bass/Moog Bass Driven CL.calmsynth"
```
