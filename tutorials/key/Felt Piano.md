# Felt Piano

The felt piano of modern ambient and chillout records is an upright with a strip of felt let down between the hammers and the strings: every note is struck by something much softer than a hammer, so the tone is muted and close, the attack a soft push rather than a strike, with the mechanism's knock left audible. Here it is built from parts: a felt mallet that feels the string it strikes, and three strings a note, a little apart in tune, as a piano has.

## 1. The felt and the strings

Replace the starting oscillator, WT1, with a mallet and set its blow to felt: the pulse a hardening spring of felt makes, which rises steeply and keeps more above its hardness than a round blow. Insert a string before the voice sum, and connect the string's struck output back to the mallet's string input, so the felt feels the string under it, giving way as the string does; the patch makes that connection a sample late, as it closes a loop.

```calmsynth
new "Felt Piano.calmsynth"
replace WT1 mallet
rename mallet1 hammer
setting hammer blow felt
insert string before "voice sum" audio
rename string1 strings
connect strings struck hammer string
```

## 2. Three strings

Three strings a note with a unison setting of 3, 0.008 semitones apart, under a cent: close enough not to beat audibly, far enough that the note's sound changes slowly as it rings, as a piano's does when its strings drift out of step. The strike point of 0.12, an eighth of the way along, is where a piano's hammer meets its string, which weakens the eighth partial. The inharmonicity of 0.0002 is a piano's in the middle of the keyboard, the upper partials a little sharp, which is part of why it sounds like a piano and not a harp. The damper comes down when the key is let go and stops the strings in 0.3 seconds.

```calmsynth
setting strings unison 3
set strings detune 0.008
set strings "strike point" 0.12
set strings inharmonicity 0.0002
set strings "top decay" 0.25
setting strings damper on
set strings "damped decay" 0.3
```

## 3. Across the keyboard

The felt is soft: the hammer rests at 150 Hz, and the key adds up to 900, so a C4 is struck at about 570 Hz and the top at about 1000: well under a concert piano's hammers at every key. The stiffening of 1.5 octaves makes a soft note's felt nearly three times softer still, and the dynamics of 20 dB makes it quieter: a velocity of 0.3 is 15 dB under one of 0.8 at C4, and at 0.4 a C4's third partial is 39 dB under its first, against 16 at 0.9. A little noise in the blow is the felt's rasp and the knock of the action.

The strings' decay comes from a function of the key, `40 * 0.03 ^ x`: about 15 seconds at C2, 7.5 at C4, 4 at C6.

```calmsynth
set hammer hardness 150
modulate note key hammer hardness 0 900
rename mod1 "hardness by key"
set hammer stiffening 1.5
set hammer dynamics 20
set hammer noise 0.05
set strings decay 0
insert function free
rename "free fn1" "decay curve"
setting "decay curve" formula "40 * 0.03 ^ x"
modulate note key "decay curve" x 0 1
rename mod1 "key to curve"
modulate "decay curve" out strings decay 1.2 40
rename mod1 "decay by key"
set "voice sum" dB 20
```

## 4. A small room

A felt piano is recorded close in a small room, so a short reverb, a little of it.

```calmsynth
insert reverb before master audio
rename reverb1 room
set room decay 1.4
set room "top decay" 0.5
set room mix 0.15
```

## 5. Macros

Felt lifts the felt off, from the muted felt piano to a soft upright. A hammer is heard as harder by octaves, not by hertz, so the macro goes through a function, `150 * (2 ^ (3 * x) - 1)`, which adds nothing at 0 and 1050 Hz at 1, the hammer's 150 Hz rest doubling three times over: each third of the macro's travel is an octave harder. Pedal lengthens the damped decay up to 4 seconds, so let-go notes ring on as if under a half-pressed sustain pedal; the sustain pedal itself, held in the host, holds every damper off as a real one does. Space adds to the room.

```calmsynth
insert macro free
rename "free macro1" felt
insert function free
rename "free fn1" "felt curve"
setting "felt curve" formula "150 * (2 ^ (3 * x) - 1)"
modulate felt value "felt curve" x 0 1
rename mod1 "felt to curve"
modulate "felt curve" out hammer hardness 0 1050
rename mod1 "felt lift"
modulate felt value "voice sum" dB 0 -7
rename mod1 "felt level"
insert macro free
rename "free macro1" pedal
setting pedal macro 2
modulate pedal value strings "damped decay" 0 4
rename mod1 "pedal depth"
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.25
rename mod1 "space mix"
modulate space value room decay 0 1.5
save "patches/key/Felt Piano CL.calmsynth"
```

A harder hammer is louder at the same velocity, so the felt macro takes the voice sum down 7 dB as it lifts.

## 6. The family

### 6.1. Muted Felt Piano

The felt softer still and the damper quicker: a muffled, intimate note, the sound of the practice pedal on an upright. Its felt macro lifts the felt by up to 400 Hz rather than 1050, as the softer felt grows louder faster as it hardens.

```calmsynth
load "patches/key/Felt Piano CL.calmsynth"
set hammer hardness 90
set "hardness by key" maximum 500
set strings "damped decay" 0.15
set "felt lift" maximum 400
set "voice sum" dB 25
save "patches/key/Muted Felt Piano CL.calmsynth"
```

### 6.2. Gated Felt Piano

The felt piano washed in a longer reverb and put through the spectral gate of Watery FM Keys, with its threshold at -40 dB and a window of 2048: the tail breaks into flickering fragments of the notes while the notes themselves pass as they are. Its space macro adds only 0.1 to the room's mix, as the room is already a large part of the sound.

```calmsynth
load "patches/key/Felt Piano CL.calmsynth"
set room decay 3
set room mix 0.25
set "space mix" maximum 0.1
set "voice sum" dB 19
insert "spectral compressor" before master audio
rename spectral1 gate
set gate "upward ratio" 1
set gate "downward ratio" 500
set gate "downward knee" 0
set gate "upward knee" 0
set gate attack 0
set gate release 0
set gate slope 0
set gate mix -1
set gate threshold -40
save "patches/key/Gated Felt Piano CL.calmsynth"
```
