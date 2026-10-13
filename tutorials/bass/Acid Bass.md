# Acid Bass

The TB-303 and the SH-101 make acid from very little: one sawtooth through a resonant low pass, an envelope that snaps the filter open at every note and lets it fall, and two performance tricks. Accent makes a note louder and throws the filter wider, so a line of sixteenths has a rhythm of its own on top of its notes; slide joins one note to the next with a short glide instead of a new attack. Turn the cutoff and resonance while the line plays and it squelches. This tutorial builds it from a saw straight into the voice sum.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1. The 303's amplitude holds while the gate is open and stops almost at once, so the sustain is 0.7 after a gentle decay, and the release is 20 milliseconds: sixteenths stay separate, with silence between them.

```calmsynth
new "Acid Bass.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" decay 1
set "amp env" sustain 0.7
set "amp env" release 0.02
```

## 2. The diode ladder

The 303's filter is a diode ladder: four poles coupled to one another rather than buffered as the Moog's are, which makes its resonance thinner and more rubbery than a ladder's, the sound that squelches. Put the 24 dB diode ladder before the voice sum's audio input, its cutoff at 250 Hz, low enough that a held note is dull, and its resonance at 0.7, well up but short of a whistle.

```calmsynth
insert "diode ladder 24 dB" before "voice sum" audio
rename diode1 filter
set filter cutoff 250
set filter resonance 0.7
```

## 3. The filter envelope

A second envelope adds to the cutoff, from 0 to 2500 Hz, and falls with no sustain: every note opens at about 2750 Hz and closes to 250. Its decay is exponential, 0.6 seconds to fall 60 dB, so most of the fall is in the first 100 milliseconds. With the resonance up, that fast fall is heard as a vowel, a "yow" at the front of every note. The modulation is renamed "env mod", after the 303's knob, as the accent and a macro will both move it.

```calmsynth
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 2500
rename mod2 "env mod"
setting "filter env" "decay shape" exponential
set "filter env" decay 0.6
set "filter env" sustain 0
```

## 4. Accent

On a 303 a note is accented or it is not. On a keyboard, velocity does the job, but a straight line from velocity would make every note a little accented. A function bends it: its formula is x cubed, so a velocity of 0.5 gives an eighth, 0.8 gives about a half, and only the hardest notes come near 1. The function's output adds up to 3000 Hz to how far the envelope opens the filter, and up to 6 dB to the voice sum. Play most notes moderately and hit the accents, and the line bites on the accents alone.

```calmsynth
insert function free
rename "free fn1" accent
setting accent formula "x ^ 3"
modulate note velocity accent x 0 1
modulate accent out "env mod" maximum 0 3000
modulate accent out "voice sum" dB 0 6
```

## 5. Slide

The 303's slide glides into the next note without starting the envelopes again. Mono with glide does exactly that: a key pressed while another is still held slides to its pitch in 60 milliseconds, the filter staying where its envelope has fallen to, and a key pressed after the last was let go starts afresh. So overlap two notes to slide between them, and play them detached to accent each.

```calmsynth
mono glide
glide time 0.06
set "voice sum" dB 2.5
```

## 6. Macros

The 303's own knobs, in order: cutoff adds up to 1500 Hz to the filter's cutoff; resonance adds up to 0.2, to 0.9, where the filter is close to singing on its own, and takes the voice sum down by up to 4 dB as it does, since the ringing peak is louder than the saw it rings on; env mod adds up to 4000 Hz to how far the envelope opens it; and decay adds up to 1.5 seconds to the envelope's fall, from a snap to a long sweep. Riding cutoff and resonance through a repeating line is the acid gesture.

```calmsynth
insert macro free
rename "free macro1" cutoff
modulate cutoff value filter cutoff 0 1500
insert macro free
rename "free macro1" resonance
setting resonance macro 2
modulate resonance value filter resonance 0 0.2
modulate resonance value "voice sum" dB 0 -4
insert macro free
rename "free macro1" "env mod amount"
setting "env mod amount" macro 3
modulate "env mod amount" value "env mod" maximum 0 4000
insert macro free
rename "free macro1" decay
setting decay macro 4
modulate decay value "filter env" decay 0 1.5
save "patches/bass/Acid Bass CL.calmsynth"
```

## 7. The family

Each of these starts from Acid Bass and changes one thing.

### 7.1. Acid Square

The 303's other wave is a square, with no even harmonics: the line is hollower and woodier, and the resonance stands out further from it. A square carries more power than a saw of the same height, so the voice sum comes down 4 dB.

```calmsynth
load "patches/bass/Acid Bass CL.calmsynth"
setting VA1 shape square
set "voice sum" dB -1.5
save "patches/bass/Acid Square CL.calmsynth"
```

### 7.2. Acid Distorted

Acid as it is usually heard, through a distortion pedal. A soft clipper between the filter and the voice sum, driven 18 dB, flattens the line's loudness, so the voice sum comes down to match, so the accents bite in tone more than level, and turns the resonant peak into a scream as the filter opens.

```calmsynth
load "patches/bass/Acid Bass CL.calmsynth"
insert "soft clipper" before "voice sum" audio
set distortion1 drive 18
set "voice sum" dB -5.5
save "patches/bass/Acid Distorted CL.calmsynth"
```

### 7.3. Acid Sub

The SH-101 has a sub oscillator: a square an octave below the main one, mixed in under it. A square inserted beside the saw at -12 semitones gives the line a floor that the filter cannot take away, as the 101's bass lines have.

```calmsynth
load "patches/bass/Acid Bass CL.calmsynth"
insert square beside VA1
set VA2 pitch -12
set "voice sum" dB -1.5
save "patches/bass/Acid Sub CL.calmsynth"
```
