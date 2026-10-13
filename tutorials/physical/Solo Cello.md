# Solo Cello

A bowed string sings because the bow sticks and slips: the string is dragged along with the bow until it tears loose, flies back, and is caught again, once a period, which makes a sawtooth at the bridge. The body takes that edge off; a cellist's vibrato, swelling in after the note has started, makes it live. The instrument kit's bowed string preset is the bow, a string cut in two at the bow's point, and a plate body of 256 short modes heard in place of the string. This tutorial plays it as a cello, with a vibrato that swells in by an envelope and the bow's place on the string on a macro.

## 1. The kit

Remove the starting oscillator, WT1, and put the bowed string before the voice sum's audio input. Its bow's speed is 0.2 and its force 0.9, a pairing that settles cleanly on every key from E1 to C7; it lands and lifts over 15 ms and plays while the key is held. Every key has a damper, so the note stops when the key comes up. The plate body rings so briefly that its modes run together into a body's colour rather than a ring.

```calmsynth
new "Solo Cello.calmsynth"
remove WT1
insert "bowed string" before "voice sum" audio
rename "instrument kit1" cello
```

A bow needs time to catch the string: the note speaks over its first 100 to 200 ms, quicker in the treble, which is the scrape at the start of a bowed note.

## 2. Level

As with every kit, a gain after the voice sum sets the level: 5.6 dB brings the phrase to about -16.5 LUFS short-term, with its true peak near -10 dBTP.

```calmsynth
insert gain before master audio
rename gain1 level
set level dB 5.6
```

## 3. A vibrato that swells in

A cellist starts a long note plain and lets the vibrato come in. A sine LFO at 5.5 Hz goes to the kit's pitch through a modulation of 0 to 0, renamed "vibrato depth", and an envelope opens its minimum and maximum: with an attack of 0.6 seconds and a sustain of 1, each note's vibrato grows from nothing to 0.12 semitones either side, 24 cents from top to bottom, over the first 0.6 seconds. The LFO is one for all notes; the envelope is each note's own, so a new note in a chord starts plain while the others are swaying.

```calmsynth
insert sine free
rename "free VA1" vibrato
set vibrato frequency 5.5
modulate vibrato audio cello pitch 0 0
rename mod1 "vibrato depth"
insert envelope free
rename "free env1" "vibrato swell"
set "vibrato swell" attack 0.6
set "vibrato swell" sustain 1
modulate "vibrato swell" level "vibrato depth" minimum 0 -0.12
modulate "vibrato swell" level "vibrato depth" maximum 0 0.12
```

## 4. Room and macros

A room, then three macros. Vibrato amount widens the vibrato by 0.2 semitones either way. Ponticello moves the bow toward the bridge: the strike point, which for a bow is its place on the string, from 0.127 of the string's length to 0.07. Nearer the bridge the bow excites more of the upper harmonics, the glassy sul ponticello sound; the centroid of C3 rises from about 450 Hz to 560. Nearer still, at 0.04, the low notes jump to a harmonic, so the macro stops at 0.07. Space opens the room, gently.

```calmsynth
insert reverb before master audio
rename reverb1 room
set room mix 0.14
set room decay 2
set room "pre-delay" 0.02
insert macro free
rename "free macro1" "vibrato amount"
modulate "vibrato amount" value "vibrato depth" minimum 0 -0.2
modulate "vibrato amount" value "vibrato depth" maximum 0 0.2
insert macro free
rename "free macro1" ponticello
setting ponticello macro 2
modulate ponticello value cello "bass strike point" 0 -0.057
modulate ponticello value cello "treble strike point" 0 -0.057
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.2
modulate space value room decay 0 1.5
save "patches/physical/Solo Cello CL.calmsynth"
```

## 5. The family

### 5.1. Solo Violin

A violin's body is smaller, its lowest air and wood resonances near 280 Hz where a cello's are near 100, and a violinist's vibrato is a little faster. Raising the plate body's lowest mode to 280 Hz moves the whole body's colour up, the centroid of C3 rising from about 430 Hz to 600 and of C5 from 670 to 900, and the vibrato goes to 6 Hz.

```calmsynth
load "patches/physical/Solo Cello CL.calmsynth"
set cello "soundboard frequency" 280
set vibrato frequency 6
set level dB 7.1
save "patches/physical/Solo Violin CL.calmsynth"
```

### 5.2. Pizzicato Cello

The same string and body, plucked by a finger instead of bowed: the kit's pluck exciter, a blow at its peak from its first sample that falls straight to nothing over the contact, with a soft fingertip's hardness of 1000 Hz in the bass and 2500 in the treble. The strings ring longer once plucked, 10 seconds in the bass and 2 in the treble, but the body and the damper still end each note when the key comes up. The ponticello macro now moves where the string is plucked.

```calmsynth
load "patches/physical/Solo Cello CL.calmsynth"
setting cello exciter pluck
set cello "bass hardness" 1000
set cello "treble hardness" 2500
set cello "bass decay" 10
set cello "treble decay" 2
set level dB 8.6
save "patches/physical/Pizzicato Cello CL.calmsynth"
```

### 5.3. Col Legno Cello

Col legno is the string struck with the wood of the bow instead of drawn by its hair: the kit's round hammer, hard as wood, 3000 Hz in the bass and 8000 in the treble, a dry, ticking, percussive note, the strings ringing longer once struck and the damper ending each note when the key comes up.

```calmsynth
load "patches/physical/Solo Cello CL.calmsynth"
setting cello exciter "round hammer"
set cello "bass hardness" 3000
set cello "treble hardness" 8000
set cello "bass decay" 10
set cello "treble decay" 2
set level dB 9.3
save "patches/physical/Col Legno Cello CL.calmsynth"
```
