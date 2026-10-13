# DX Marimba

The DX7's marimba is two sine waves, one modulating the other's phase at a ratio that is not a whole number. Frequency modulation puts sidebands either side of the carrier at the modulator's frequency apart; at a ratio of 3.5 those land at 2.5, 4.5, 6, and 8 times the note, where no harmonic series has them, and that clang of partials that do not belong to one note is what the ear takes for a struck piece of wood. Let the modulation's depth fall away in a fifth of a second and the clang is only the strike, leaving the carrier's sine to ring as the bar does. An inharmonic ratio for the strike, and a falling index to make it a strike, is the whole of FM percussion. Here it is built in CalmSynth from the starting patch.

## 1. The classic FM kit

Replace the starting oscillator, WT1, with the classic FM kit. A new kit is two operators as a stack: operator 2 feeds the phase of operator 1, and operator 1 goes to the output. Each operator's index is the amplitude of its output: for operator 1, which goes to the output, it is the level; for operator 2, it is how far it pushes operator 1's phase, in radians, which sets how many sidebands are heard. Both indexes rest at 0 here, so envelopes can add to them, and operator 2 runs at 3.5 times the note.

```calmsynth
new "DX Marimba.calmsynth"
replace WT1 "classic fm"
rename FM1 marimba
set marimba "operator 1 index" 0
set marimba "operator 2 index" 0
set marimba "operator 2 ratio" 3.5
```

## 2. The bar's ring

An envelope on operator 1's index is the note's level, as an amplitude envelope would be. Exponential, with no sustain, it falls 60 dB in 1.4 seconds whether the key is held or not, as a bar does once struck; the release is exponential and a second long, so letting the key go early does not choke the bar.

```calmsynth
insert envelope free
rename "free env1" "bar env"
modulate "bar env" level marimba "operator 1 index" 0 1
setting "bar env" "decay shape" exponential
setting "bar env" "release shape" exponential
set "bar env" attack 0.001
set "bar env" decay 1.4
set "bar env" sustain 0
set "bar env" release 1
```

Played now, it is a plain sine: operator 2 has no index yet, so it modulates nothing.

## 3. The strike

A second envelope adds to operator 2's index, from 0 to 1.5 radians, and falls 60 dB in a quarter of a second. At the moment of the strike operator 1 is spread into its sidebands at 2.5 and 4.5 times the note, each only a couple of decibels under the fundamental, and fainter ones above; within a tenth of a second they have fallen away and the sine is left. The brighter partials go first, as each pair of sidebands needs more index than the last.

```calmsynth
insert envelope free
rename "free env1" "strike env"
modulate "strike env" level marimba "operator 2 index" 0 1.5
rename mod2 "strike depth"
setting "strike env" "decay shape" exponential
set "strike env" attack 0
set "strike env" decay 0.25
set "strike env" sustain 0
```

## 4. The tuned overtone

A real marimba's bar is cut away underneath so that its second mode rings two octaves above the note, which is what makes it sound in tune where a plain wooden bar does not. A third operator, sent to the output and not into another, plays it: ratio 4, its index at most 0.35, about 9 dB under the fundamental, with an envelope of its own that falls in half a second, faster than the fundamental, as the higher mode does.

```calmsynth
setting marimba operators 3
setting marimba "operator 3 destination" output
set marimba "operator 3 index" 0
set marimba "operator 3 ratio" 4
insert envelope free
rename "free env1" "overtone env"
modulate "overtone env" level marimba "operator 3 index" 0 0.35
setting "overtone env" "decay shape" exponential
set "overtone env" attack 0.001
set "overtone env" decay 0.5
set "overtone env" sustain 0
set "overtone env" release 0.3
```

## 5. Velocity

A harder blow is louder and brighter. The velocity adds to the strike depth's maximum, up to 2 radians more, so a hard note is spread into more sidebands; and to the voice sum's dB, from -14 at the softest to 0 at the hardest.

```calmsynth
modulate note velocity "strike depth" maximum 0 2
modulate note velocity "voice sum" dB -14 0
```

## 6. A little room

A modest reverb after the voice sum, and the voice sum's dB for the patch's loudness.

```calmsynth
insert reverb before master audio
rename reverb1 room
set room decay 1.4
set room mix 0.12
set "voice sum" dB 4
```

## 7. Macros

Three macros: how hard the mallet is (mallet, adding to the strike's depth), how long the bar rings (ring), and how much room (space). Each adds to what it moves, so at 0 the patch is as built above.

```calmsynth
insert macro free
rename "free macro1" mallet
modulate mallet value "strike depth" maximum 0 3
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value "bar env" decay 0 2.5
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.4
save "patches/key/DX Marimba CL.calmsynth"
```

## 8. The family

Each of these starts from DX Marimba and changes one thing or a few.

### 8.1. DX Vibes

A vibraphone's bars are metal, and ring for seconds. The bar and its overtone ring four times as long, and the strike is softer, as a vibes player's mallets are yarn. The notes now ring into each other, so the voice sum comes down 3 dB.

```calmsynth
load "patches/key/DX Marimba CL.calmsynth"
set "bar env" decay 5
set "bar env" release 1.5
set "overtone env" decay 2
set "strike depth" maximum 0.8
set "voice sum" dB 1
save "patches/key/DX Vibes CL.calmsynth"
```

### 8.2. DX Kalimba

A kalimba's tine is a bar clamped at one end, whose second mode is near six times the note, not four, and whose strike is a thumb's pluck, a little higher in its clang. The overtone's ratio goes to 6 and the strike's to 5.5.

```calmsynth
load "patches/key/DX Marimba CL.calmsynth"
set marimba "operator 3 ratio" 6
set marimba "operator 2 ratio" 5.5
set "bar env" decay 2
save "patches/key/DX Kalimba CL.calmsynth"
```

### 8.3. DX Glockenspiel

A glockenspiel's bars are steel, thin and untuned underneath, so their second mode is near 2.76 times the note and they ring for seconds. The whole kit goes up an octave, as a glockenspiel sounds an octave above where it is written; the overtone moves to 2.76 and rings for more than a second; and the strike is lighter. Ringing longer, it comes down 2 dB.

```calmsynth
load "patches/key/DX Marimba CL.calmsynth"
set marimba pitch 12
set marimba "operator 3 ratio" 2.76
set "overtone env" decay 1.5
set "bar env" decay 3
set "strike depth" maximum 1
set "voice sum" dB 2
save "patches/key/DX Glockenspiel CL.calmsynth"
```
