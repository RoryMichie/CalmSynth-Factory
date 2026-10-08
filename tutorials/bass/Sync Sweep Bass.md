# Sync Sweep Bass

Hard sync is two oscillators, one restarting the other. The sync source runs at the note's pitch; every time it starts a cycle, it sends the synced oscillator back to the start of its own cycle, whatever it was doing. So the note's pitch is always the source's, and the synced oscillator's own pitch becomes timbre: tuned above the source, it fits a cycle and a part of a cycle into each of the source's, and the cut-off part is a jump that sounds as a bright, vocal resonance. Sweep the synced oscillator's pitch down at the start of every note and that resonance falls through the harmonics with a tearing "yow" no filter makes. On a lead it is the Prophet-5's sync sweep; here it is short and low, a bass that talks on every note. It is built in CalmSynth from the starting patch.

## 1. The synced oscillator

Replace the saw with a wavetable oscillator, as only the wavetable oscillator has a sync input, and write a sawtooth into its table: the harmonics formula "1 / h" gives every harmonic at one over its number, which is a saw. Rename the table to say so, and turn the oscillator's sync to hard.

```calmsynth
new "Sync Sweep Bass.calmsynth"
replace VA1 wavetable
rename WT1 "synced osc"
table harmonics "synced osc" "1 / h"
table rename "synced osc" saw
setting "synced osc" sync hard
```

## 2. The sync source

A second wavetable oscillator is the sync source. Inserted free it would be an LFO, so make it play per voice and follow the key. Connect its phase output to the synced oscillator's sync input, which restarts the synced oscillator each time the source's phase rises through 0. The source's own table is a sine, so its sound is useful too: connected to the voice sum, it is a sub under the bass, at the note's own pitch whatever the sync does.

```calmsynth
insert wavetable free
rename "free WT1" "sync source"
voicing "sync source" per-voice
setting "sync source" "key tracking" 1
connect "sync source" phase "synced osc" sync
connect "sync source" audio "voice sum" audio
```

Played now, the saw is unchanged: both oscillators are at the note's pitch, so every restart falls where the synced oscillator was starting a cycle anyway. Hard sync at a whole-number ratio (an octave, a twelfth, two octaves) does nothing at all, which is worth hearing once. Set the synced oscillator's pitch 5 semitones up, a ratio of 1.33, and the pitch heard is still the note, but the tone has a resonance near the fourth and fifth harmonics.

```calmsynth
set "synced osc" pitch 5
```

## 3. The amplitude envelope

An envelope on the voice sum's amplitude, multiplying it from 0 to 1: a quick attack, a fall in 0.4 seconds to a sustain of 0.8, and a short release, as a bass line wants.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.003
set "amp env" decay 0.4
set "amp env" sustain 0.8
set "amp env" release 0.08
```

## 4. The sweep

A second envelope adds to the synced oscillator's pitch: 24 semitones at the start of each note, falling 60 dB in a quarter of a second back to the 5 it rests at. The resonance starts two octaves higher and falls through the harmonics within a tenth of a second or so.

```calmsynth
insert envelope free
rename "free env1" "sweep env"
modulate "sweep env" level "synced osc" pitch 0 24
rename mod2 "sweep depth"
setting "sweep env" "decay shape" exponential
set "sweep env" attack 0
set "sweep env" decay 0.25
set "sweep env" sustain 0
```

## 5. Taming the top

Each restart is a jump, and a jump has harmonics as high as they go. A state-variable low pass at 3 kHz, before the voice sum, keeps the bass out of the way of everything above it without touching the sweep's vowel.

```calmsynth
insert "low pass" before "voice sum" audio
rename filter1 "top cut"
set "top cut" cutoff 3000
```

The low pass is inserted before the voice sum's audio, so the sub from the sync source goes through it too, untouched at its pitch.

## 6. Playing it as a bass

One note at a time, each starting the envelopes afresh. The velocity adds to the sweep depth, up to 12 semitones more for the hardest note, and to the voice sum's dB, from -8 to 0. The voice sum's dB sets the patch's loudness.

```calmsynth
mono retrigger
modulate note velocity "sweep depth" maximum 0 12
modulate note velocity "voice sum" dB -8 0
set "voice sum" dB -3
```

## 7. Macros

Three macros: the sync knob itself (sync, adding up to 12 semitones to the synced oscillator's resting pitch, which changes the vowel the note settles on), how long the sweep takes (yow, up to 0.6 seconds more of the sweep's decay), and how open the top is (bright, up to 6000 Hz more on the low pass).

```calmsynth
insert macro free
rename "free macro1" sync
modulate sync value "synced osc" pitch 0 12
insert macro free
rename "free macro1" yow
setting yow macro 2
modulate yow value "sweep env" decay 0 0.6
insert macro free
rename "free macro1" bright
setting bright macro 3
modulate bright value "top cut" cutoff 0 6000
save "patches/bass/Sync Sweep Bass CL.calmsynth"
```

## 8. The family

Each of these starts from Sync Sweep Bass and changes one thing or a few.

### 8.1. Sync Rise Bass

The sweep turned around: the envelope rises over a fifth of a second and holds, so each note opens up rather than closing, a "wow" in place of a "yow".

```calmsynth
load "patches/bass/Sync Sweep Bass CL.calmsynth"
set "sweep env" attack 0.2
set "sweep env" sustain 1
set "sweep depth" maximum 10
set "voice sum" dB -4.5
save "patches/bass/Sync Rise Bass CL.calmsynth"
```

### 8.2. Sync Sweep Bass Glide

Notes held together glide into each other over 60 milliseconds and do not restart the sweep, so a legato line talks only where it is played detached.

```calmsynth
load "patches/bass/Sync Sweep Bass CL.calmsynth"
mono glide
glide time 0.06
save "patches/bass/Sync Sweep Bass Glide CL.calmsynth"
```

### 8.3. Sync Sweep Bass Deep

The sweep from three octaves up and resting on a ratio of 1.5, 7 semitones, where the resonance sits on the third harmonic: a deeper vowel.

```calmsynth
load "patches/bass/Sync Sweep Bass CL.calmsynth"
set "synced osc" pitch 7
set "sweep depth" maximum 36
set "top cut" cutoff 2000
set "voice sum" dB -2
save "patches/bass/Sync Sweep Bass Deep CL.calmsynth"
```
