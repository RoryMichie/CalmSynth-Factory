# Grand Piano

The instrument kit's piano preset is a whole grand in one module: a felt hammer for each note that strikes one, two, or three strings and feels them push back, the strings of a note coupled at the bridge so the note falls fast and then slowly, dampers that come down when a key is let go, a soundboard of 768 modes heard on two sides, and a bank of sympathetic strings that ring under the pedal. Everything that changes over the keyboard is a pair of inputs, one at the bass end and one at the treble, and the kit measures itself so that every key comes out at about the same loudness. This tutorial plays it as it comes, gives it a level and a room, and puts the hammer's felt on a macro. The one idea is that a kit is an instrument already voiced: the work is in what is around it.

## 1. The kit

Remove the starting oscillator, WT1, and put the piano before the voice sum's audio input. No envelope is wanted: the strings ring after the key until the dampers stop them, and the kit holds its voice while they do.

```calmsynth
new "Grand Piano.calmsynth"
remove WT1
insert piano before "voice sum" audio
rename "instrument kit1" piano
```

A note's sound is the hammer's blow shaped by how hard it is: the felt is 450 Hz at the bottom of the keyboard and 15000 Hz at the top, taken along a geometric line between, and a softer note is struck 14 dB softer and 1.5 octaves duller at the lowest velocity. The strings are stretched sharp by their stiffness, as a real piano's are, and the board colours each partial by the modes it lands near, so no two keys sound quite alike.

## 2. Level after the voice sum

The kit is an instrument of two halves: each note's hammer and strings run in its voice, and the board and the sympathetic strings run once for all of them. Its audio output comes from the shared half, so the voice sum adds it once, as it is, and the voice sum's amplitude and dB do not touch it. The level is therefore set by a gain of its own after the voice sum.

```calmsynth
insert gain before master audio
rename gain1 level
set level dB 3.3
```

At 3.3 dB the phrase of chords reads about -18 LUFS short-term with its true peak near -4 dBTP. A piano's hammer makes a sharp attack, about 14 dB above the sound that follows, so the true peak and not the loudness is what limits it.

## 3. The room

A piano is rarely heard dry. A reverb after the level, with a short pre-delay of 15 ms, a decay of 1.8 seconds, and a mix of 0.12, puts it in a modest room that leaves it dry enough to mix.

```calmsynth
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 1.8
set room "pre-delay" 0.015
```

## 4. Macros

The first macro, felt, softens the hammer at both ends of the keyboard: it takes 280 Hz from the bass hardness, leaving 170 Hz, and 7000 Hz from the treble, leaving 8000. The blow keeps its area however hard it is, so the low partials stay where they were and the upper ones fall away; the macro also lifts both ends of the level pair by 4 dB so the softer piano does not sound only quieter. Its two hardness modulations are renamed so a variation can change their depth.

The second macro, space, opens the room: up to 0.3 more mix and 2.5 seconds more decay.

```calmsynth
insert macro free
rename "free macro1" felt
modulate felt value piano "bass hardness" 0 -280
rename mod1 "felt on bass"
modulate felt value piano "treble hardness" 0 -7000
rename mod1 "felt on treble"
modulate felt value piano "bass level" 0 4
modulate felt value piano "treble level" 0 4
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.3
modulate space value room decay 0 2.5
save "patches/key/Grand Piano CL.calmsynth"
```

## 5. The family

Each of these starts from Grand Piano and changes one thing or a few.

### 5.1. Upright Piano

The board is what makes the grand sound large and its stereo wide: through it, the sides of one note are only loosely alike. A plate of 48 modes from 85 Hz, 14 dB under the strings, with the strings themselves heard straight, is a smaller instrument heard close, nearly mono, and brighter, since nothing rolls off its upper partials.

```calmsynth
load "patches/key/Grand Piano CL.calmsynth"
setting piano body plate
setting piano "soundboard modes" 48
set piano "soundboard frequency" 85
set piano "soundboard level" -14
set piano "soundboard strings level" 0
set level dB 4.5
save "patches/key/Upright Piano CL.calmsynth"
```

### 5.2. Honky-Tonk Piano

The upright with its strings out of tune with one another: a detune of 0.15 semitones puts each note's outer strings 15 cents either side of the pitch, so the three beat against each other several times a second instead of slowly, as a bar-room piano no one has tuned.

```calmsynth
load "patches/key/Grand Piano CL.calmsynth"
setting piano body plate
setting piano "soundboard modes" 48
set piano "soundboard frequency" 85
set piano "soundboard level" -14
set piano "soundboard strings level" 0
set piano detune 0.15
set level dB 5.8
save "patches/key/Honky-Tonk Piano CL.calmsynth"
```

### 5.3. Soft Grand

A softer felt from the start, 300 Hz in the bass and 12000 in the treble, with the hammer's knock and the dampers' fall brought up so the mechanism is heard, as on a piano recorded close with its lid down. The felt macro's reach on the bass is halved, so at its top the bass hammer is still 150 Hz.

```calmsynth
load "patches/key/Grand Piano CL.calmsynth"
set piano "bass hardness" 300
set piano "treble hardness" 12000
set "felt on bass" maximum -150
set piano knock -15
set piano "damper noise" -22
save "patches/key/Soft Grand CL.calmsynth"
```
