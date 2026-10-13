# Shepard Pad

Roger Shepard's tone is a chord of octaves, every octave of one note at once, under a fixed bell-shaped curve of loudness: the octaves in the middle of the hearing range loud, those at the bottom and the top fading to nothing. Play a C and then the C above it, and the curve has not moved: the second note sounds the same as the first. So the pitch has a name but no octave, and a scale played upward goes on rising forever without getting higher. Risset's endless glissando, which Endless Riser builds from eight gliding sines, is the same idea in motion; here it is a playable pad, where every note is a Shepard tone and the keyboard is a circle. It is built in CalmSynth from a saw straight into the voice sum.

## 1. The envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw.

```calmsynth
new "Shepard Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.8
set "amp env" sustain 1
set "amp env" release 2.5
```

## 2. A table of octaves

A note's octaves are its harmonics 1, 2, 4, 8, and so on: the harmonics whose number is a power of two. A wavetable of those harmonics alone is an octave chord in one oscillator. The trouble is the curve: a wavetable's harmonics follow the note, so the loudest octave would move up with every key, and the C an octave up would sound an octave up. The curve has to stay where it is in hertz while the note moves.

The answer is a table with a frame for every key, each with the curve drawn where that key needs it, and the note's pitch choosing the frame. Write 73 frames, one for each semitone from C1 to C7. In frame z, from 0 to 1, the note is at log2 of its hertz = 5.0313 + 6 z (5.0313 is log2 of C1's 32.7 Hz, and 6 octaves span the table). Harmonic h of that note is at 5.0313 + 6 z + log2(h) octaves above 1 Hz. Its amplitude is a bell curve centred at 9.6, about 780 Hz, over about an octave and a fifth either side; every harmonic that is not a power of two is 0. The phases follow log2(h) squared, which spreads the octaves' peaks apart so the wave is not one tall spike.

```calmsynth
replace VA1 wavetable
table harmonics WT1 "if(abs(log2(h) - round(log2(h))) < 0.001, exp(0 - (5.0313 + 6 * z + log2(h) - 9.6) ^ 2 / 2.88), 0)" --phase "0.25 * log2(h) ^ 2" --frames 1-73
table rename WT1 "shepard octaves"
table normalize WT1
```

## 3. The note chooses the frame

The note's pitch output runs from -69 to 58, semitones from A4. C1 is -45 and C7 is 27, which should be frames 0 and 1; a modulation maps the pitch's whole range onto its minimum and maximum, so from -0.333333 at -69 to 1.430556 at 58 puts every key on its own frame exactly. Beyond C1 and C7 the frame is held at its end.

```calmsynth
modulate note pitch WT1 frame -0.333333 1.430556
```

Measured, a held C2, F#2, C3, C4, G4 and C5 each read -18 LUFS short-term with the centroid at 923 to 989 Hz: the same loudness and the same brightness over three octaves, which is the Shepard tone. A C3 reads as partials at 131, 262, 523, 1047, 2093 and 4186 Hz, the loudest at 523 and 1047. Above C5 the bottom of the curve has no octaves left under the note, and C6 is 2 dB quieter and brighter.

## 4. Chorus of copies, room

Three unison copies a tenth of a semitone apart make the octave chord shimmer rather than stand still; a chorus and a reverb widen it. The velocity lowers the voice sum by up to 6 dB for the softest notes, so a pad can be played quietly.

```calmsynth
setting WT1 unison 3
setting WT1 "random phase" 1
set WT1 detune 0.1
modulate note velocity "voice sum" dB -6 0
insert chorus before master audio
set chorus1 mix 0.3
insert reverb before master audio
set reverb1 mix 0.18
set reverb1 decay 5
```

## 5. Macros

Brightness, the main gesture, moves the curve up an octave, by reading every key's frame an octave lower: the same octaves, the upper ones louder. Attack slows the fade-in. Width spreads the copies further apart, toward a detuned wash. Space brings in the reverb, lowering the voice sum as it does.

```calmsynth
insert macro free
rename "free macro1" brightness
modulate brightness value WT1 frame 0 -0.166667
insert macro free
rename "free macro1" attack
setting attack macro 2
modulate attack value "amp env" attack 0 3
insert macro free
rename "free macro1" width
setting width macro 3
modulate width value WT1 detune 0 0.3
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
modulate space value reverb1 decay 0 5
modulate space value "voice sum" dB 0 -4
save "patches/pad/Shepard Pad CL.calmsynth"
```

## 6. The family

Each of these starts from Shepard Pad and changes one thing or a few.

### 6.1. Shepard Glide Drone

Mono, with a glide of four seconds, the frame follows the pitch as it glides, so the curve stays put while the octaves slide under it. Play a C and then, still holding it or with the sustain pedal down, the B below: a glide needs the last key held, and the drone slides down a semitone. Then play the B-flat, the A, and on down the scale, as far as the keyboard goes, and it falls and falls, as Risset's glissando does, but at the player's pace, and it can turn round and climb. One note sounds at a time, so the voice sum comes up 4.5 dB to stand with the chords of the rest.

```calmsynth
load "patches/pad/Shepard Pad CL.calmsynth"
mono glide
glide time 4
set "amp env" attack 2
set "amp env" release 4
set "voice sum" dB 4.5
save "patches/pad/Shepard Glide Drone CL.calmsynth"
```

### 6.2. Shepard Pad Narrow

With the curve narrowed to about two thirds of an octave either side, only two or three octaves of each note are loud: the pad is purer and more like a single note, but its octave still cannot be placed. Its energy is in fewer octaves, so it is louder, and the voice sum comes down 1.5 dB.

```calmsynth
load "patches/pad/Shepard Pad CL.calmsynth"
table harmonics WT1 "if(abs(log2(h) - round(log2(h))) < 0.001, exp(0 - (5.0313 + 6 * z + log2(h) - 9.6) ^ 2 / 0.9), 0)" --phase "0.25 * log2(h) ^ 2" --frames 1-73
table rename WT1 "shepard octaves narrow"
table normalize WT1
set "voice sum" dB -1.5
save "patches/pad/Shepard Pad Narrow CL.calmsynth"
```

### 6.3. Shepard Pad Fifths

With every harmonic a power of two times 1 or 3 in the table, the octaves of the note's fifth sound under the same curve too: each key is an open fifth with no octave, an organ's mixture stop without its foundation.

```calmsynth
load "patches/pad/Shepard Pad CL.calmsynth"
table harmonics WT1 "if(abs(log2(h) - round(log2(h))) < 0.001 or abs(log2(h / 3) - round(log2(h / 3))) < 0.001, exp(0 - (5.0313 + 6 * z + log2(h) - 9.6) ^ 2 / 2.88), 0)" --phase "0.25 * log2(h) ^ 2" --frames 1-73
table rename WT1 "shepard fifths"
table normalize WT1
save "patches/pad/Shepard Pad Fifths CL.calmsynth"
```
