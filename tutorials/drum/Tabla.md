# Tabla

The tabla is a pair of hand drums from North India: the small, high dayan under the right hand and the big, low bayan under the left. What sets the dayan apart from every other drum is the black disc in the middle of its skin, the syahi: layers of a paste of iron filings and starch, built up thicker toward the centre. Its weight pulls the skin's modes into line, so that where a plain skin rings at 1, 1.59, 2.14 times its lowest mode, the dayan rings at 1, 2, 3, 4, and 5. C. V. Raman measured this in the 1920s: the dayan is a drum with a harmonic series, and so it has a pitch, tuned to the tonic of the music. Here the dayan is a resonator of the string kind, whose modes are the whole multiples, and its strokes are four keys, as in the Conga tutorial: where the finger lands sets which harmonics ring, and how the hand stays on the skin sets how long.

## 1. A finger on a tuned skin

The starting patch's oscillator, WT1, becomes a mallet, the finger, and a resonator goes after it, the dayan. The string kind gives the whole multiples, and its places shape them as a string's: a mode is struck by how far it moves at the strike point, sin(n pi x), so a stroke in the middle sounds the odd harmonics and one near the edge sounds them all. That is not how a round skin's places work, but it is how a tabla player's strokes come out: the rim strokes are bright with upper harmonics, the centre strokes round. With key tracking off the dayan is at 294 Hz, D4, on every key.

```calmsynth
new "Tabla.calmsynth"
replace WT1 mallet
rename mallet1 finger
set finger hardness 1500
set finger dynamics 18
set finger noise 0.05
insert resonator before "voice sum" audio
rename resonator1 dayan
setting dayan kind string
setting dayan modes 24
setting dayan "key tracking" off
set dayan frequency 294
set dayan "top decay" 0.15
set dayan "pickup point" 0.13
```

The finger's hardness of 1500 Hz is a fingertip on a tight skin, two thirds of a millisecond. The top decay of 0.15 seconds makes the upper harmonics fall fast and leaves the lower ones ringing, and hearing the dayan at 0.13 of the way along hears all its harmonics.

## 2. Four strokes on four keys

Two maps from the key, as in the Conga tutorial, set where each stroke lands and how long the skin rings. C3 is na, the index finger flicking the rim while the ring finger rests on the skin: struck at 0.07, nearly at the edge, so the harmonics from the second to the fifth are louder than the fundamental, which the resting finger damps, ringing for 0.6 seconds. C sharp 3 is tin, the finger on the open skin between rim and syahi: struck at 0.2, its fourth and fifth harmonics quieter, ringing for 0.9. D3 is tun, the finger on the syahi's centre and lifted: struck at 0.5, where only the odd harmonics move, so the fundamental leads and rings for 1.2 seconds. D sharp 3 is te, the fingers flat on the syahi and left there: struck at 0.3 and stopped in 0.06 seconds.

```calmsynth
insert map free
rename "free map1" "stroke place"
setting "stroke place" entries 4
set "stroke place" "entry 1 in" -21
set "stroke place" "entry 1 out" 0.07
set "stroke place" "entry 2 in" -20
set "stroke place" "entry 2 out" 0.2
set "stroke place" "entry 3 in" -19
set "stroke place" "entry 3 out" 0.5
set "stroke place" "entry 4 in" -18
set "stroke place" "entry 4 out" 0.3
modulate note key "stroke place" in -69 58
set dayan "strike point" 0
modulate "stroke place" out dayan "strike point" 0.07 0.5
insert map free
rename "free map1" "stroke decay"
setting "stroke decay" entries 4
set "stroke decay" "entry 1 in" -21
set "stroke decay" "entry 1 out" 0.6
set "stroke decay" "entry 2 in" -20
set "stroke decay" "entry 2 out" 0.9
set "stroke decay" "entry 3 in" -19
set "stroke decay" "entry 3 out" 1.2
set "stroke decay" "entry 4 in" -18
set "stroke decay" "entry 4 out" 0.06
modulate note key "stroke decay" in -69 58
set dayan decay 0
modulate "stroke decay" out dayan decay 0.06 1.2
```

## 3. Drive and a room

A soft clipper takes the front of each stroke down, so the drum stands as loud as the others, and the voice sum's dB after it sets the loudness. A tabla is one drum, so the patch is mono with retriggering: te after na stops the ringing na, as the flat fingers do. A room after the voice sum.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 drive
set drive drive 22
set "voice sum" dB 3
mono retrigger
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 0.9
set room mix 0.08
```

## 4. Macros

Tuning is a macro whose range runs from -1 to 1 and rests in its middle: it moves the dayan 40 Hz either way, about two and a half semitones, to meet the tonic. Ring lengthens the three open strokes by up to 1.2 seconds, leaving te stopped. Room brings the room up, and takes the dry drum down 4 dB, as a ringing, tuned drum fills a room more than most.

```calmsynth
insert macro free
rename "free macro1" tuning
setting tuning range -- "-1 to 1"
modulate tuning value dayan frequency -40 40
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value "stroke decay" "entry 1 out" 0 0.8
modulate ring value "stroke decay" "entry 2 out" 0 1.2
modulate ring value "stroke decay" "entry 3 out" 0 1.2
modulate ring value "voice sum" dB 0 -3
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 3
modulate "room amount" value room mix 0 0.3
modulate "room amount" value room decay 0 1
modulate "room amount" value "voice sum" dB 0 -4
save "patches/drum/Tabla CL.calmsynth"
```

## 5. The family

Each starts from Tabla.

### 5.1. Bayan

The bayan is the big metal or clay drum under the left hand, its syahi set off to one side, so its tuning is looser and its note low: 100 Hz, ringing longer, struck with the flat of the fingers.

```calmsynth
load "patches/drum/Tabla CL.calmsynth"
set dayan frequency 100
set finger hardness 700
set "stroke decay" "entry 2 out" 1.4
set "stroke decay" "entry 3 out" 1.8
set "voice sum" dB 3
save "patches/drum/Bayan CL.calmsynth"
```

### 5.2. Bayan Meend

The bayan's own sound is ghe with the heel of the hand pressing into the skin after the stroke, stretching it, so the note swoops up: the meend. An envelope modulating the skin's frequency upward does it: with an attack of 0.35 seconds and a sustain of 1 it rises as the palm presses and stays while the key is held, 40 Hz up, from 100 to 140, about six semitones. Played slowly, as meend is, the phrase is less dense, so the voice sum comes up 4 dB.

```calmsynth
load "patches/drum/Bayan CL.calmsynth"
insert envelope free
rename "free env1" palm
set palm attack 0.35
set palm sustain 1
set palm release 0.3
modulate palm level dayan frequency 0 40
set "voice sum" dB 7
save "patches/drum/Bayan Meend CL.calmsynth"
```

### 5.3. High Tabla

A small dayan tuned high, to A4, as for a female voice or an instrument's tonic, its strokes shorter and brighter.

```calmsynth
load "patches/drum/Tabla CL.calmsynth"
set dayan frequency 440
set finger hardness 2200
set "stroke decay" "entry 3 out" 0.9
set "voice sum" dB 2.5
save "patches/drum/High Tabla CL.calmsynth"
```
