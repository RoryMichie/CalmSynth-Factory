# Ring Mod Bell

Ring modulation multiplies two sounds together. Two sine waves multiplied give neither of themselves, only two new sines, at the sum of their frequencies and at the difference. Tune the second sine to a ratio of the note that is not a whole number and the sum and difference land between the harmonics, where no single pitched string or pipe puts anything: inharmonic partials, which the ear hears as metal. With the note itself kept underneath and the inharmonic partials fading faster than it, as a struck bell's upper partials do, two sines and a multiplication are a bell. Here it is built in CalmSynth from the starting patch.

## 1. The ring modulator

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Set the oscillator's shape to sine and put a gain module after it, before the voice sum. A gain's amplitude is a plain multiplier, and what is connected to it multiplies, so anything connected there multiplies the sound: a gain is a ring modulator waiting for a second signal.

```calmsynth
new "Ring Mod Bell.calmsynth"
replace WT1 saw
setting VA1 shape sine
insert gain before "voice sum" audio
rename gain1 ring
```

## 2. The modulator

A second sine, inserted free, is an LFO; make it play per voice and follow the key, and pitch it 17.58 semitones above the note, a ratio of 2.76. Connect its audio to the ring's amplitude from -1 to 1, so the amplitude is the modulator itself, swinging through 0 to negative; the gain then puts out the note's sine times the modulator's.

```calmsynth
insert sine free
rename "free VA1" modulator
voicing modulator per-voice
setting modulator "key tracking" 1
set modulator pitch 17.58
modulate modulator audio ring amplitude -1 1
rename mod1 "ring wave"
```

Played now, the note is gone. Measured at C4 (261.6 Hz), there are two partials, at 460.6 and 983.9 Hz: 2.76 less 1 and 2.76 plus 1 times the note, as the arithmetic of a product of sines says. Had the modulation run from 0 to 1 instead, the amplitude would never have gone negative, and the note's own sine would be left between the two: that is amplitude modulation, and the difference between the two is only where the minimum sits.

## 3. The note underneath

Connect the sine straight to the voice sum as well, beside the ring, so the note is heard at full level with the ring's two partials above it, each about 6 dB under it. The partials 1, 1.76, and 3.76 times the note: the first gives the bell its pitch, and the 1.76, close to a minor seventh, its sour, bell-like colour.

```calmsynth
connect VA1 audio "voice sum" audio
```

## 4. Two decays

A struck bell rings long, and its upper partials die first. An envelope on the voice sum's amplitude is the whole bell's ring: exponential, falling 60 dB in 5 seconds, with a long release so letting go of the key does not choke it. A second envelope, also connected to the ring's amplitude, multiplies the modulator, so it fades only the ring's partials; its decay is 2 seconds, which, with the whole bell's 5 seconds on top, makes the upper partials fall 60 dB in about 1.4.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" "decay shape" exponential
setting "amp env" "release shape" exponential
set "amp env" attack 0.001
set "amp env" decay 5
set "amp env" sustain 0
set "amp env" release 3
insert envelope free
rename "free env1" "ring env"
modulate "ring env" level ring amplitude 0 1
setting "ring env" "decay shape" exponential
setting "ring env" "release shape" exponential
set "ring env" attack 0
set "ring env" decay 2
set "ring env" sustain 0
set "ring env" release 1.5
```

## 5. Velocity

A harder strike is louder and more clangorous. The velocity adds to the voice sum's dB, from -12 at the softest to 0, and to the ring's dB, from -9 to 0, so a soft note is mostly its pitch and a hard one mostly metal.

```calmsynth
modulate note velocity "voice sum" dB -12 0
modulate note velocity ring dB -9 0
```

## 6. A room

A bell wants a space to ring into: a reverb after the voice sum, 2.5 seconds, mixed at 0.15. The voice sum's dB sets the patch's loudness.

```calmsynth
insert reverb before master audio
rename reverb1 room
set room decay 2.5
set room mix 0.15
set "voice sum" dB -2
```

## 7. Macros

Three macros: the modulator's ratio (ratio, adding up to 7 semitones to its pitch, which moves both partials and changes the metal from one bell to another), how long the clang lasts (clang, up to 4 seconds more of the ring envelope's decay), and the room (space, its mix up to 0.35 more).

```calmsynth
insert macro free
rename "free macro1" ratio
modulate ratio value modulator pitch 0 7
insert macro free
rename "free macro1" clang
setting clang macro 2
modulate clang value "ring env" decay 0 4
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.35
save "patches/key/Ring Mod Bell CL.calmsynth"
```

## 8. The family

Each of these starts from Ring Mod Bell and changes one thing or a few.

### 8.1. Ring Mod Gong

The modulator at the square root of two, 6 semitones up, puts the partials at 0.41 and 2.41 times the note: one below the note, a low hum, and one above. With the bell ringing for 10 seconds, it is a gong.

```calmsynth
load "patches/key/Ring Mod Bell CL.calmsynth"
set modulator pitch 6
set "amp env" decay 10
set "ring env" decay 6
set "voice sum" dB -3
save "patches/key/Ring Mod Gong CL.calmsynth"
```

### 8.2. Ring Mod Glass

The modulator at 3.5 times the note, 21.69 semitones up, puts the partials at 2.5 and 4.5 times it, high and clear; with a shorter ring it is struck glass.

```calmsynth
load "patches/key/Ring Mod Bell CL.calmsynth"
set modulator pitch 21.69
set "amp env" decay 4
set "ring env" decay 1
set "voice sum" dB -1
save "patches/key/Ring Mod Glass CL.calmsynth"
```

### 8.3. Ring Mod Sweet Bell

The modulator from 0 to 1 instead of -1 to 1 is amplitude modulation, which keeps the note's own sine in the ring as well, so the note is stronger and the partials each 6 dB weaker: a rounder, sweeter bell, closer to a vibraphone.

```calmsynth
load "patches/key/Ring Mod Bell CL.calmsynth"
set "ring wave" minimum 0
set "voice sum" dB -3
save "patches/key/Ring Mod Sweet Bell CL.calmsynth"
```
