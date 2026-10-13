# Filter FM Growl

A filter's cutoff is usually moved slowly, by an envelope or an LFO. Move it at audio rate, with an oscillator, and the filter no longer sweeps: it opens and closes hundreds of times a second, in step with the note, and that flutter is heard as new harmonics, a buzzing, rasping edge that no setting of a still filter gives. That is filter FM, the trick of modular and semi-modular synthesizers for snarling basses. With the modulating oscillator at half the note, the rasp sits under the note as a growl; tuned a few cents off the half, the growl rolls over slowly. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. A resonant low pass

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Put a low pass before the voice sum, at 500 Hz with a Q of 4: a saw through a resonant filter, a plain, slightly nasal bass.

```calmsynth
new "Filter FM Growl.calmsynth"
replace WT1 saw
insert "low pass" before "voice sum" audio
rename filter1 filter
set filter cutoff 500
set filter Q 4
```

The state-variable low pass works out its coefficients afresh every sample, so its cutoff can move at audio rate without zipper noise or blowing up.

## 2. The modulating oscillator

A sine inserted free is an LFO; make it play per voice and follow the key, so it runs at the note's pitch. Its audio adds to the filter's cutoff, from 450 Hz below the rest to 450 above, so the cutoff swings between 50 and 950 Hz once every cycle of the note. The modulation is renamed "fm depth" so a macro can reach it.

```calmsynth
insert sine free
rename "free VA1" "fm osc"
voicing "fm osc" per-voice
setting "fm osc" "key tracking" 1
modulate "fm osc" audio filter cutoff -450 450
rename mod1 "fm depth"
```

Measured at C2, with the modulator at the note's own pitch, the harmonics from the 10th to the 13th come up from between 18 and 28 dB under the fundamental, as the still filter leaves them, to about 11 under: a flat, buzzing band above the filter, moving with the note. The cutoff swings only so far, as a cutoff at or below 0 holds the filter still, and the swing is set so it never quite gets there.

## 3. Half the note, a little off

Pitch the modulator down an octave, to half the note. Now the filter opens on every other cycle of the saw more than the one between, so successive cycles differ and the sound repeats only every two cycles: a component an octave under the note appears, and the harmonics between come up, which is heard as a growl under the note rather than a buzz on it. Set it 20 cents short of the octave, -11.8 semitones, and the two drift against each other, so the growl rolls over and back: measured at C2, the pitch wavers at 0.76 Hz and the brightness moves over more than an octave, at no steady rate. The roll is quicker on higher notes, as the drift is a share of the note.

```calmsynth
set "fm osc" pitch -11.8
```

## 4. Playing it as a bass

An envelope on the voice sum's amplitude, multiplying it from 0 to 1, with a short attack, a fall to 0.75, and a quick release; one note at a time, each starting afresh. The velocity adds to the cutoff, up to 400 Hz more, so a harder note growls brighter, and to the voice sum's dB, from -8 to 0.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.003
set "amp env" decay 0.4
set "amp env" sustain 0.75
set "amp env" release 0.08
mono retrigger
modulate note velocity filter cutoff 0 400
modulate note velocity "voice sum" dB -8 0
set "voice sum" dB 1
```

## 5. Macros

Three macros: how hard the growl is (growl, widening the fm depth by up to 400 Hz either way), how fast it rolls (roll, adding up to 0.6 semitones to the modulator's pitch, so it drifts further from the half), and the cutoff (bright, up to 1500 Hz more).

```calmsynth
insert macro free
rename "free macro1" growl
modulate growl value "fm depth" maximum 0 400
modulate growl value "fm depth" minimum 0 -400
insert macro free
rename "free macro1" roll
setting roll macro 2
modulate roll value "fm osc" pitch 0 0.6
insert macro free
rename "free macro1" bright
setting bright macro 3
modulate bright value filter cutoff 0 1500
save "patches/bass/Filter FM Growl CL.calmsynth"
```

## 6. The family

Each of these starts from Filter FM Growl and changes one thing or a few.

### 6.1. Filter FM Buzz

The modulator back at the note's own pitch: no growl under the note, only the buzzing band on top of it, as a distorted bass has.

```calmsynth
load "patches/bass/Filter FM Growl CL.calmsynth"
set "fm osc" pitch 0
save "patches/bass/Filter FM Buzz CL.calmsynth"
```

### 6.2. Filter FM Snarl

The modulator at a fifth above, 1.5 times the note: the saw and the modulator line up only every two cycles of the note, so it too has an octave under it, but with the odd harmonics of the modulator in the rasp. Rolled a little off, as the growl is.

```calmsynth
load "patches/bass/Filter FM Growl CL.calmsynth"
set "fm osc" pitch 7.2
set "voice sum" dB 1.5
save "patches/bass/Filter FM Snarl CL.calmsynth"
```

### 6.3. Filter FM Growl Pluck

The amplitude falling away with no sustain, 60 dB in 0.9 seconds: a growling pluck for a riff, with room between the notes.

```calmsynth
load "patches/bass/Filter FM Growl CL.calmsynth"
setting "amp env" "decay shape" exponential
set "amp env" decay 0.9
set "amp env" sustain 0
set "voice sum" dB 3.7
save "patches/bass/Filter FM Growl Pluck CL.calmsynth"
```
