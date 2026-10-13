# Classical Guitar

A plucked string is the simplest of the physical models and the one where place matters most. Where the finger plucks decides which harmonics the string starts with: a string set moving at a point cannot move any harmonic that has a still point there, so plucked an eighth of the way from the bridge it has almost no eighth harmonic, and plucked over the soundhole it is round and soft. The string alone is thin; a guitar's sound is the string through a wooden box. This tutorial builds the finger, the string with its pluck point, and the body from parts, with the pluck point on a macro.

## 1. Finger and string

Replace the starting oscillator, WT1, with a mallet, renamed finger: one short blow a note, 2500 Hz hard, a fingertip with a little nail, with a touch of noise so no two plucks are alike. Put a string between it and the voice sum. The string is a Karplus-Strong loop, a delay line a period long with a loss filter, which rings at the note and its harmonics.

The strike point of 0.13 is the pluck's place along the string. Each harmonic n is driven by how far the string moves at that point, sin(n pi 0.13), so the eighth harmonic, whose still point is at 0.125, is nearly gone, and the fourth to sixth are strongest: measured on E2, the fourth and fifth harmonics are the loudest, the seventh is 13 dB under them, and the eighth 22 dB under.

The damper is on, so when the key comes up the string falls in 0.25 seconds, a left-hand finger lifting off the fret; the sustain pedal holds it.

```calmsynth
new "Classical Guitar.calmsynth"
replace WT1 mallet
rename mallet1 finger
set finger hardness 2500
set finger noise 0.05
insert string before "voice sum" audio
rename string1 string
set string "strike point" 0.13
setting string damper on
set string "damped decay" 0.25
```

## 2. Decay by the key

A low string rings for many seconds and a high one for less. A function of the key, `12 * 0.1 ^ x`, gives the string's decay from 12 seconds at the bottom of the keyboard to 1.2 at the top, about 6 seconds at E2, and passes through unchanged into the decay, which rests at 0. The modulation is renamed for the variations. A top decay of 0.4 seconds makes the harmonics above 4 kHz die quickly, as nylon's do.

```calmsynth
insert function free
rename "free fn1" "decay by key"
modulate note key "decay by key" x 0 1
setting "decay by key" formula "12 * 0.1 ^ x"
set string decay 0
modulate "decay by key" out string decay 1.2 12
rename mod2 "decay range"
set string "top decay" 0.4
```

## 3. The body

A guitar's top and the air in its box have a few strong low resonances, the lowest near 100 Hz, and many weaker ones above. A resonator with key tracking off is such a body: a plate of 48 modes from 98 Hz, ringing only 0.12 seconds, so it colours every note rather than ringing on its own. It is one body for all the strings, so it is fed from the voice sum, set to play once for all voices, and heard beside the strings through a gain of its own, 6 dB under them. A resonator inserted free starts per voice, and left so it would be fed the whole sum in every voice, a chord of four notes reaching the body four times over.

```calmsynth
insert resonator free
rename "free resonator1" body
setting body "key tracking" off
voicing body global
setting body kind plate
setting body modes 48
set body frequency 98
set body decay 0.12
set body "top decay" 0.05
connect "voice sum" audio body audio
insert gain free
rename "free gain1" "body level"
connect body audio "body level" audio
connect "body level" audio master audio
set "body level" dB -6
```

## 4. Level, room, and macros

The voice sum's dB at 8 brings the pluck phrase to about -16 LUFS short-term, and a room follows. Every key from E2 to E5 peaks within 1.5 dB of the others.

The first macro, pluck position, moves the pluck from 0.13 to 0.30 of the string, from near the bridge to near the soundhole: the upper harmonics fall away and the low ones grow, the centroid falling from about 1000 Hz to 660, and since a pluck in the middle is louder the macro brings the voice sum down 1.5 dB as it goes. The second, body resonance, lifts the body 3 dB and lets it ring 0.08 seconds longer, a bigger, boomier box, the voice sum coming down 2 dB to keep the level. The third, space, opens the room by up to 0.2 more mix and 1.5 seconds more decay.

```calmsynth
set "voice sum" dB 8
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 1.6
set room "pre-delay" 0.015
insert macro free
rename "free macro1" "pluck position"
modulate "pluck position" value string "strike point" 0 0.17
modulate "pluck position" value "voice sum" dB 0 -1.5
insert macro free
rename "free macro1" "body resonance"
setting "body resonance" macro 2
modulate "body resonance" value "body level" dB 0 3
modulate "body resonance" value body decay 0 0.08
modulate "body resonance" value "voice sum" dB 0 -2
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.2
modulate space value room decay 0 1.5
save "patches/pluck/Classical Guitar CL.calmsynth"
```

## 5. The family

### 5.1. Steel-String Guitar

Steel strings under a pick: a harder blow at 6000 Hz, a little stiffness (an inharmonicity of 0.00005, which stretches the upper partials sharp as a steel string's are), a top decay of a second so the shimmer lasts, the pluck a little nearer the bridge at 0.1, and a body tuned a little higher.

```calmsynth
load "patches/pluck/Classical Guitar CL.calmsynth"
set finger hardness 6000
set string inharmonicity 0.00005
set string "top decay" 1
set string "strike point" 0.1
set body frequency 110
set "voice sum" dB 2
save "patches/pluck/Steel-String Guitar CL.calmsynth"
```

### 5.2. Banjo

A banjo's body is a drum: the strings' bridge stands on a skin stretched over a hoop. The body's kind becomes a membrane, its lowest mode at 300 Hz, and a hard pick near the bridge, at 0.08, plucks bright; the body is as loud as the strings, as a banjo's head is; the strings ring for a third as long, from 4 seconds at the bottom to 0.4 at the top, through the decay range.

```calmsynth
load "patches/pluck/Classical Guitar CL.calmsynth"
set finger hardness 7000
set string "strike point" 0.08
setting body kind membrane
set body frequency 300
set body decay 0.08
set "decay range" minimum 0.4
set "decay range" maximum 4
set "body level" dB 0
set "voice sum" dB 0.7
save "patches/pluck/Banjo CL.calmsynth"
```

### 5.3. Koto

The koto's silk or nylon strings are plucked with picks on the fingers, very near the bridge, and left to ring: the pluck at 0.06, the damper off so a note rings on after the key, a top decay of 1.5 seconds, and a body that is a long bar of paulownia wood rather than a box, tuned to 160 Hz.

```calmsynth
load "patches/pluck/Classical Guitar CL.calmsynth"
set finger hardness 5000
set string "strike point" 0.06
set string "top decay" 1.5
setting string damper off
setting body kind bar
set body frequency 160
set "voice sum" dB 1.8
save "patches/pluck/Koto CL.calmsynth"
```
