# Funk Clav

The Hohner Clavinet is a keyboard of struck strings with guitar pickups. Each key pushes a rubber tip, the tangent, up against its string near one end, and the string rings between the tangent and the bridge until the key comes up, when a strip of yarn wound through the strings stops it dead. The tangent is hard and small, so it drives the string almost evenly up to a few kilohertz, and the pickups sit near the string's end, where they hear the upper partials far more than the fundamental: a bright, thin, percussive note that cuts through a funk record. Played through an envelope filter, every note says "wow". Here it is built from parts: a hard mallet into a string, and a bell filter that an envelope sweeps.

## 1. The tangent and the string

Replace the starting oscillator, WT1, with a mallet, the tangent, and insert a string before the voice sum. The tangent's hardness of 3000 Hz is a contact a third of a millisecond long, driving the string's partials alike up to about 1500 Hz. The string's strike point and pickup point are where the tangent meets it and where the pickup hears it, as shares of its length; a partial with a still point at either is missing. At a strike point of 0.12 and a pickup point of 0.4, the fifth and tenth partials are missing, as each has a still point at 0.4, and the fundamental, which moves little near the ends, sits a few decibels under the second to fourth.

```calmsynth
new "Funk Clav.calmsynth"
replace WT1 mallet
rename mallet1 tangent
set tangent hardness 3000
set tangent dynamics 18
insert string before "voice sum" audio
rename string1 string
set string "strike point" 0.12
set string "pickup point" 0.4
set string decay 3
set string "top decay" 0.6
set string inharmonicity 0.00005
setting string damper on
set string "damped decay" 0.04
insert "dc blocker" before "voice sum" audio
```

The damper is the yarn: when the key comes up, the string stops in 0.04 seconds, so a clav part's rhythm is in how long each key is held as much as in when it is played. The stiffening of the tangent, an octave at its rest, makes a soft note duller as well as quieter.

## 2. The envelope filter

A bell filter after the string, 9 dB up with a Q of 3, is a resonant peak; an envelope sweeps it up from 500 Hz by up to 2000 at the front of each note and lets it fall back in a fraction of a second, which is an envelope filter's "wow". Velocity scales the sweep, from 1500 Hz less at the softest to 500 more at the hardest, so a hard note quacks higher.

```calmsynth
insert bell before "voice sum" audio
rename EQ1 wah
set wah frequency 500
set wah Q 3
set wah gain 9
insert envelope free
rename "free env1" "wah env"
modulate "wah env" level wah frequency 0 2000
rename mod1 "wah depth"
setting "wah env" "decay shape" exponential
set "wah env" attack 0.01
set "wah env" decay 0.4
set "wah env" sustain 0
modulate note velocity "wah depth" maximum -1500 500
rename mod1 "wah touch"
```

At a velocity of 0.8 the peak starts at 2600 Hz, is at 1500 by 50 milliseconds, and is back near 500 by a fifth of a second.

## 3. Compressor and phaser

A struck string's note is loudest in its first few milliseconds and falls from there, and the clav's thin, bright wave has high peaks for its loudness, so a recorded clav is nearly always compressed. A compressor after the voice sum with a fast attack of 0.15 milliseconds, its threshold at -24 dB and a ratio of 4, holds the front of each note down and lets its body through; it brought the peaks 3 dB nearer the loudness here, and its makeup of 10 dB sets the patch's level. After it, a phaser at a mix of 0 for a macro to open: the clav's other classic effect.

```calmsynth
insert compressor before master audio
rename comp1 compressor
set compressor threshold -24
set compressor attack 0.00015
set compressor release 0.022
set compressor makeup 10
insert phaser before master audio
set phaser1 mix 0
set phaser1 rate 0.4
set "voice sum" dB 6
```

## 4. Macros

Quack adds up to 6 dB more to the wah's peak, a deep envelope filter at the top. Pickup moves the pickup point from 0.4 toward the end, to 0.15, as the clav's pickup switches do: thinner and brighter, the fundamental falling further under the upper partials. Mute shortens the string's ring from 3 seconds to 0.3, the clav's mute slider, a muted pizzicato pluck at the top. Phaser mixes the phaser in up to half. A shorter note and a phaser's notches both read quieter, by about 4 dB at the top of either macro: the voice sum cannot make up for it, as it is before the compressor, which presses a louder note back down, and raising the compressor's makeup raised the peaks past the patch's limit, so the level is left to the player.

```calmsynth
insert macro free
rename "free macro1" quack
modulate quack value wah gain 0 6
rename mod1 "quack depth"
insert macro free
rename "free macro1" pickup
setting pickup macro 2
modulate pickup value string "pickup point" 0 -0.25
rename mod1 "pickup move"
insert macro free
rename "free macro1" mute
setting mute macro 3
modulate mute value string decay 0 -2.7
rename mod1 "mute depth"
insert macro free
rename "free macro1" "phaser amount"
setting "phaser amount" macro 4
modulate "phaser amount" value phaser1 mix 0 0.5
rename mod1 "phaser mix"
save "patches/key/Funk Clav CL.calmsynth"
```

## 5. The family

### 5.1. Envelope Filter Clav

The wah's peak at 15 dB and sharper, a Q of 5, and the sweep reaching 3000 Hz above the rest: the fully quacking clav of seventies funk.

```calmsynth
load "patches/key/Funk Clav CL.calmsynth"
set wah gain 15
set wah Q 5
set "wah depth" maximum 3000
set "quack depth" maximum 3
save "patches/key/Envelope Filter Clav CL.calmsynth"
```

### 5.2. Muted Clav

A softer tangent, 1500 Hz, the string's ring short, 0.7 seconds, and the wah lower: a dull, muted pluck that sits under a groove. Its mute macro shortens it further, to 0.1 seconds. Its check plays a funk riff of short chords rather than the folder's held ones, as a muted clav is played.

```calmsynth
load "patches/key/Funk Clav CL.calmsynth"
set tangent hardness 1500
set string decay 0.7
set "mute depth" maximum -0.6
set wah gain 5
set compressor makeup 14.5
save "patches/key/Muted Clav CL.calmsynth"
```
