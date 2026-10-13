# Concert Harp

The instrument kit is a piano when it starts, but its exciter and its part are settings, and any exciter acts on any part. A harp is the piano's strings plucked instead of struck, with one string a note, no dampers, and a lighter body. This tutorial makes it from the piano preset by changing settings, which is the kit's other use: not a fixed instrument but a set of physical pieces, each pair of inputs a law over the keyboard. The family turns the same strings into a harpsichord and a hammered dulcimer.

## 1. From piano to harp

Remove the starting oscillator, WT1, put the piano before the voice sum's audio input, and change what it is. The exciter becomes a pluck: a blow at its peak from its first sample, falling straight to nothing over the contact, whose spectrum falls 6 dB an octave above its hardness where the hammer's falls far faster, so it is bright. One string a note, as a harp has; no dampers, as a harp's strings ring until the player stops them; no sympathetic strings. The body becomes a plate of 64 modes from 120 Hz, 12 dB under the strings, which are heard straight; the hammer's knock and the dampers' noise are taken out.

```calmsynth
new "Concert Harp.calmsynth"
remove WT1
insert piano before "voice sum" audio
rename "instrument kit1" harp
setting harp exciter pluck
setting harp strings 1
setting harp "dampers to" 0
setting harp sympathetic off
setting harp body plate
setting harp "soundboard modes" 64
set harp "soundboard frequency" 120
set harp "soundboard level" -12
set harp "soundboard strings level" 0
set harp knock -60
set harp "damper noise" -60
```

## 2. The strings' laws

Each pair is a law from A0 to C8. The finger is soft in the bass, 800 Hz, and firmer in the treble, 4000; a harpist plucks near the middle of the string, at 0.3 of its length, which drives the low harmonics and leaves out every multiple of about three and a third. Gut and nylon are barely stiff, an inharmonicity from 0.00002 to 0.0005. The bass strings ring 15 seconds and the top ones 1.5, and their upper partials die sooner, in 3 and 0.5.

```calmsynth
set harp "bass hardness" 800
set harp "treble hardness" 4000
set harp "bass strike point" 0.3
set harp "treble strike point" 0.3
set harp "bass stiffness" 0.00002
set harp "treble stiffness" 0.0005
set harp "bass decay" 15
set harp "treble decay" 1.5
set harp "bass top decay" 3
set harp "treble top decay" 0.5
```

The kit evens itself at these rests, so every C from C2 to C7 is in tune within 6 cents and peaks within about 2 dB of the others.

## 3. Level, room, and macros

A gain after the voice sum sets the level, since the kit's audio comes from its shared half; 5.5 dB brings the pluck phrase to about -16 LUFS short-term. A harp is usually heard in a hall, so its room is a little larger than the others'.

The first macro, near the board, moves the pluck from 0.3 of the string to 0.1, the harpist's près de la table: plucked near the soundboard, the string sounds thinner and more like a guitar, the centroid rising from about 690 Hz to 1030. Its two modulations are renamed so a variation can shorten their reach. The second, space, opens the room by up to 0.2 more mix and 1.5 seconds more decay; undamped strings keep feeding a reverb, and further than that its peaks build up.

```calmsynth
insert gain before master audio
rename gain1 level
set level dB 5.5
insert reverb before master audio
rename reverb1 room
set room mix 0.15
set room decay 2.2
set room "pre-delay" 0.02
insert macro free
rename "free macro1" "near the board"
modulate "near the board" value harp "bass strike point" 0 -0.2
rename mod1 "board on bass"
modulate "near the board" value harp "treble strike point" 0 -0.2
rename mod1 "board on treble"
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.2
modulate space value room decay 0 1.5
save "patches/pluck/Concert Harp CL.calmsynth"
```

## 4. The family

### 4.1. Harpsichord

A harpsichord plucks its strings with a quill near the end, and every key has a damper. Two strings a note, a hundredth of a semitone apart; dampers on every key, falling in 0.08 seconds; a hard pluck, 2500 to 8000 Hz, at a tenth of the string, so the upper harmonics are as strong as the first; and almost no dynamics, 3 dB, as a quill plucks the same however the key is struck. The near the board macro is shortened to reach 0.05, where a harpsichord's lute stop plucks, thin and reedy.

```calmsynth
load "patches/pluck/Concert Harp CL.calmsynth"
setting harp strings 2
set harp detune 0.01
setting harp "dampers to" 127
set harp "bass damped decay" 0.08
set harp "treble damped decay" 0.08
set harp dynamics 3
set harp stiffening 0
set harp "bass hardness" 2500
set harp "treble hardness" 8000
set harp "bass strike point" 0.1
set harp "treble strike point" 0.1
set harp "bass top decay" 6
set harp "treble top decay" 1.5
set "board on bass" maximum -0.05
set "board on treble" maximum -0.05
set level dB 8.8
save "patches/pluck/Harpsichord CL.calmsynth"
```

Measured at C4, the second to seventh harmonics stand level with the first or above it, and the ninth is 10 dB under: the bright, nasal plucked tone, with no change of colour between soft and hard notes.

### 4.2. Hammered Dulcimer

The same strings struck instead of plucked, by a round hammer, two strings a note on every key, 0.05 semitones apart so they shimmer against each other, struck a little nearer the end, and left undamped to ring into each other as a dulcimer's do. The near the board macro now reaches 0.05.

```calmsynth
load "patches/pluck/Concert Harp CL.calmsynth"
setting harp exciter "round hammer"
setting harp strings 2
setting harp "two strings from" 0
set harp detune 0.05
set harp "bass hardness" 1500
set harp "treble hardness" 5000
set harp "bass strike point" 0.12
set harp "treble strike point" 0.12
set "board on bass" maximum -0.07
set "board on treble" maximum -0.07
set level dB 6.5
save "patches/pluck/Hammered Dulcimer CL.calmsynth"
```

### 4.3. Clavichord

A clavichord's key pushes a brass tangent up into the string and holds it there: the string is struck at its very end, and the tangent, pressed harder, sounds louder, the one early keyboard with dynamics. A round hammer at 3000 to 9000 Hz at 0.05 of the string, two strings a note, dampers on every key falling in 0.05 seconds, and dynamics of 24 dB. The near the board macro reaches only 0.03.

```calmsynth
load "patches/pluck/Concert Harp CL.calmsynth"
setting harp exciter "round hammer"
setting harp strings 2
setting harp "two strings from" 0
set harp detune 0.01
setting harp "dampers to" 127
set harp "bass damped decay" 0.05
set harp "treble damped decay" 0.05
set harp "bass hardness" 3000
set harp "treble hardness" 9000
set harp "bass strike point" 0.05
set harp "treble strike point" 0.05
set harp dynamics 24
set "board on bass" maximum -0.02
set "board on treble" maximum -0.02
save "patches/pluck/Clavichord CL.calmsynth"
```
