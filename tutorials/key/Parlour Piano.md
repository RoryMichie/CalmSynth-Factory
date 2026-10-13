# Parlour Piano

A piano built from parts: a felt hammer, a course of three strings, a damper, and a soundboard every note shares, with everything that changes over the keyboard given by a function of the key. The instrument kit's piano does all of this inside one module; building it by hand shows what each law does and lets any of them be bent. This one is voiced soft and close, a small parlour piano in a living room, with hammers softer than a concert grand's. Its ideas are the felt hammer that feels the string, and the laws over the keyboard, of which the level law is the one that makes the rest playable.

## 1. Hammer and strings

Replace the starting oscillator, WT1, with a mallet, renamed hammer, and set its blow to felt: a hardening spring rather than a smooth hump, whose pulse rises steeply and keeps more of its spectrum above its hardness. A little noise is the felt's rasp. The dynamics of 18 dB and stiffening of 1.5 octaves make the softest note 18 dB quieter and a softer, duller blow.

Put a string between it and the voice sum, with a unison of three strings 0.02 semitones apart, as a piano's middle and treble notes have, so the note beats slowly as it rings. The damper falls in 0.15 seconds when the key comes up, unless the sustain pedal is down. Connecting the string's struck output back to the hammer's string input lets the felt feel the string it strikes: the patch makes that connection delayed by a sample, and the hammer's give of 0.3 says how far the string's motion pushes back on the felt, so a string still moving from the last blow shortens or lengthens the next.

```calmsynth
new "Parlour Piano.calmsynth"
replace WT1 mallet
rename mallet1 hammer
setting hammer blow felt
set hammer noise 0.04
set hammer dynamics 18
set hammer stiffening 1.5
insert string before "voice sum" audio
rename string1 strings
setting strings unison 3
set strings detune 0.02
setting strings damper on
set strings "damped decay" 0.15
connect strings struck hammer string
set hammer give 0.3
```

The give is kept small on purpose. At a give of 1 and more in the top two octaves, a soft hammer's contact outlasts the string's period and the felt feeds on the returning wave: E7 came out 7 to 10 dB over its neighbours.

## 2. Laws over the keyboard

Each law is a function whose x is the note's key, modulated from 0 to 1 over the whole keyboard, and whose output passes unchanged into the part it sets, which rests at 0.

* Hardness, `100 * 80 ^ x`: 100 Hz at the bottom of the keyboard, about 800 at C4, and 8000 at the top. Bass strings are long and heavy and are struck by large, soft hammers; treble strings by small, hard ones.
* Stiffness, `0.0001 * 100 ^ x`: the inharmonicity B, which stretches each string's partials sharp, from 0.0001 to 0.01, as a short, thick treble string is stiffer than a long bass one.
* Decay, `12 * 0.1 ^ x`: 12 seconds at the bottom to 1.2 at the top.
* Top decay, `1 * 0.2 ^ x`: the partials at 4 kHz die in a second in the bass and a fifth of one in the treble, darker than a concert grand.
* Strike point, `0.12 * 0.5 ^ x`: the hammer strikes about an eighth of the way along a bass string and a sixteenth along a treble one, so the treble keeps its upper partials.

The hardness, stiffness, and decay modulations are renamed for the macro and the variations.

```calmsynth
insert function free
rename "free fn1" "hardness by key"
modulate note key "hardness by key" x 0 1
setting "hardness by key" formula "100 * 80 ^ x"
set hammer hardness 0
modulate "hardness by key" out hammer hardness 100 8000
rename mod2 "hardness range"
insert function free
rename "free fn1" "stiffness by key"
modulate note key "stiffness by key" x 0 1
setting "stiffness by key" formula "0.0001 * 100 ^ x"
modulate "stiffness by key" out strings inharmonicity 0.0001 0.01
rename mod3 "stiffness range"
insert function free
rename "free fn1" "decay by key"
modulate note key "decay by key" x 0 1
setting "decay by key" formula "12 * 0.1 ^ x"
set strings decay 0
modulate "decay by key" out strings decay 1.2 12
rename mod4 "decay range"
insert function free
rename "free fn1" "top decay by key"
modulate note key "top decay by key" x 0 1
setting "top decay by key" formula "1 * 0.2 ^ x"
set strings "top decay" 0
modulate "top decay by key" out strings "top decay" 0.2 1
insert function free
rename "free fn1" "strike point by key"
modulate note key "strike point by key" x 0 1
setting "strike point by key" formula "0.12 * 0.5 ^ x"
modulate "strike point by key" out strings "strike point" 0.06 0.12
```

## 3. The level law

With every other law in place, the keys are far from even: a harder, stiffer treble string struck nearer its end gives a sharper peak, and measured one key at a time the peaks rise 15 dB from A0 to C8. A gain between the strings and the voice sum, its dB set by a fifth function of the key, takes that out. The formula `0 - 15 * (x - 0.472) - 30 * max(0, x - 0.78)` is 0 dB at C4, falls 15 dB across the keyboard, and falls faster above E7 where the top octave climbs most. Its output declares its own lowest and highest, -14.52 and 7.08, and the modulation passes them through.

```calmsynth
insert gain before "voice sum" audio
rename gain1 level
insert function free
rename "free fn1" "level by key"
modulate note key "level by key" x 0 1
setting "level by key" formula "0 - 15 * (x - 0.472) - 30 * max(0, x - 0.78)"
modulate "level by key" out level dB -14.52 7.08
```

Measured at velocity 0.8, every C from C1 to C8 then peaks within 3.5 dB of the others, and their RMS over the note within 2.5 dB.

## 4. Soundboard, level, and room

The soundboard is a resonator with key tracking off: a plate of 48 modes from 85 Hz, ringing 0.6 seconds, each mode driven by one over the square root of its number so the upper ones are softer. It is one board for every note, so it is set to play once for all voices, fed from the voice sum, and heard 14 dB under the strings through a gain of its own. The voice sum's amplitude goes to 1 and its dB to 7.8; the hammer's attack stands about 15 dB over the sound that follows, so the true peak sets the level and the chords read about -19.5 LUFS short-term. A room follows.

```calmsynth
set "voice sum" amplitude 1
set "voice sum" dB 7.8
insert resonator free
rename "free resonator1" soundboard
setting soundboard "key tracking" off
voicing soundboard global
setting soundboard kind plate
setting soundboard modes 48
setting soundboard aspect 1.6
setting soundboard "level formula" "1 / sqrt(n)"
set soundboard frequency 85
set soundboard decay 0.6
set soundboard "top decay" 0.25
set soundboard "strike point" 0.3
set soundboard "pickup point" 0.65
connect "voice sum" audio soundboard audio
insert gain free
rename "free gain1" "board level"
connect soundboard audio "board level" audio
connect "board level" audio master audio
set "board level" dB -14
insert reverb before master audio
rename reverb1 room
set room mix 0.14
set room decay 1.8
set room "pre-delay" 0.015
```

## 5. Macros

The first macro, una corda, softens every hammer by half, as a piano's left pedal does by shifting the hammers onto the softer, less worn felt beside their grooves: it takes 50 Hz from the bottom of the hardness range and 4000 from the top, and lifts the voice sum 5 dB to make up for the softer blow. The second, space, opens the room.

```calmsynth
insert macro free
rename "free macro1" "una corda"
modulate "una corda" value "hardness range" minimum 0 -50
modulate "una corda" value "hardness range" maximum 0 -4000
modulate "una corda" value "voice sum" dB 0 5
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.25
modulate space value room decay 0 2
save "patches/key/Parlour Piano CL.calmsynth"
```

## 6. The family

### 6.1. Muted Parlour Piano

The strings ring a tenth as long, from 3 seconds at the bottom to 0.3 at the top, through the decay range: a short, dry, palm-muted piano that leaves room in a dense mix, as pop records often damp a piano with felt or a towel over the strings.

```calmsynth
load "patches/key/Parlour Piano CL.calmsynth"
set "decay range" minimum 0.3
set "decay range" maximum 3
set "voice sum" dB 8.3
save "patches/key/Muted Parlour Piano CL.calmsynth"
```

### 6.2. Prepared Piano

John Cage prepared pianos by wedging bolts, screws, and rubber between the strings. A bolt makes a string far stiffer and damps it: the stiffness range is raised ten times, from 0.001 to 0.1, so the partials are stretched far from the harmonic series and the note clangs like a bell; the decay range is cut to a fifth, from 2.4 seconds to 0.24, so each note thuds and dies, and the voice sum comes up to keep the level.

```calmsynth
load "patches/key/Parlour Piano CL.calmsynth"
set "stiffness range" minimum 0.001
set "stiffness range" maximum 0.1
set "decay range" minimum 0.24
set "decay range" maximum 2.4
set "voice sum" dB 9.2
save "patches/key/Prepared Piano CL.calmsynth"
```

### 6.3. Sustained Parlour Piano

The dampers switched off, as if the sustain pedal were always down: every note rings out its full decay whatever the keys do, and chords blur into one another, the washed piano of ambient records.

```calmsynth
load "patches/key/Parlour Piano CL.calmsynth"
setting strings damper off
save "patches/key/Sustained Parlour Piano CL.calmsynth"
```
