# Conga

A conga is a skin stretched over a tall barrel, played with the hands. What makes it a conga rather than any drum is that one drum gives several sounds: the open tone, where the fingers strike near the rim and bounce off so the skin rings; the slap, where the cupped hand cracks against the edge and stays, so the skin sounds bright and is stopped at once; the muted tone, the open stroke with the fingers left on the skin; and the bass tone, the flat palm in the middle of the head. Here the skin is a resonator of the membrane kind, the hand a mallet, and the four strokes are four keys, set by three maps from the key.

## 1. A hand on a skin

The starting patch's oscillator, WT1, becomes a mallet, the hand, and a resonator goes after it, the skin. The membrane kind gives the modes of a round skin held at its edge, which are not whole multiples of the lowest: 1, 1.59, 2.14, 2.30, 2.65, and on, crowding closer together as they rise. That crowding is the sound of a drum rather than a string. With key tracking off the skin is at one pitch, 220 Hz, whatever key is played, as a conga is tuned and stays.

```calmsynth
new "Conga.calmsynth"
replace WT1 mallet
rename mallet1 hand
insert resonator before "voice sum" audio
rename resonator1 head
setting head kind membrane
setting head modes 128
setting head "key tracking" off
set head frequency 220
set head "top decay" 0.08
set head "pickup point" 0.3
setting head "level formula" "1 / sqrt(n)"
set hand dynamics 18
set hand noise 0.1
```

The 128 modes reach above 3 kHz, where a slap's crack lives. The level formula turns each mode down by the square root of its number, so the many crowded upper modes do not bury the lowest one, which is the drum's note. The top decay of 0.08 seconds makes everything above the lowest few modes die within a tenth of a second, as a skin's upper modes do, so the tone settles onto its note. The hand's dynamics of 18 dB is how much softer the softest stroke is; a tenth of its blow is noise, the rasp of skin on skin.

## 2. Four strokes on four keys

Each stroke differs in three things: how hard the hand is, how long the skin rings, and where on the skin it lands. A map takes the key and gives out a number for each key it holds. The note's key output is in semitones from A4, so C3 is -21, C sharp 3 is -20, D3 is -19, and D sharp 3 is -18. Modulating the key into the map's input from -69 to 58, the key output's own range, passes it through unchanged, and modulating the map's output into a rest of 0 by the lowest and highest of its entries passes those through unchanged too.

The first map sets the hand's hardness: 900 Hz for the open and muted tones, the fingers; 5000 Hz for the slap, the hard edge of the hand; 250 Hz for the bass tone, the soft palm.

```calmsynth
insert map free
rename "free map1" "stroke hardness"
setting "stroke hardness" entries 4
set "stroke hardness" "entry 1 in" -21
set "stroke hardness" "entry 1 out" 900
set "stroke hardness" "entry 2 in" -20
set "stroke hardness" "entry 2 out" 5000
set "stroke hardness" "entry 3 in" -19
set "stroke hardness" "entry 3 out" 900
set "stroke hardness" "entry 4 in" -18
set "stroke hardness" "entry 4 out" 250
modulate note key "stroke hardness" in -69 58
set hand hardness 0
modulate "stroke hardness" out hand hardness 250 5000
```

The second sets the skin's decay: 0.8 seconds for the open tone, which rings; 0.12 for the slap and 0.07 for the muted tone, which the hand stops; 0.3 for the bass tone, which the palm damps a little as it leaves.

```calmsynth
insert map free
rename "free map1" "stroke decay"
setting "stroke decay" entries 4
set "stroke decay" "entry 1 in" -21
set "stroke decay" "entry 1 out" 0.8
set "stroke decay" "entry 2 in" -20
set "stroke decay" "entry 2 out" 0.12
set "stroke decay" "entry 3 in" -19
set "stroke decay" "entry 3 out" 0.07
set "stroke decay" "entry 4 in" -18
set "stroke decay" "entry 4 out" 0.3
modulate note key "stroke decay" in -69 58
set head decay 0
modulate "stroke decay" out head decay 0.07 0.8
```

The third sets where the stroke lands. A membrane's strike point runs from its centre, 0, to its edge, 1. Struck in the centre, the skin rings only in the modes that are round about the middle, the lowest and the few at 2.30 and 3.60 times it, which is the bass tone's hollow thud. Near the edge every mode is struck: 0.6 for the fingers, and 0.92, nearly at the rim, for the slap.

```calmsynth
insert map free
rename "free map1" "stroke place"
setting "stroke place" entries 4
set "stroke place" "entry 1 in" -21
set "stroke place" "entry 1 out" 0.6
set "stroke place" "entry 2 in" -20
set "stroke place" "entry 2 out" 0.92
set "stroke place" "entry 3 in" -19
set "stroke place" "entry 3 out" 0.6
set "stroke place" "entry 4 in" -18
set "stroke place" "entry 4 out" 0
modulate note key "stroke place" in -69 58
set head "strike point" 0
modulate "stroke place" out head "strike point" 0 0.92
```

Keys outside the four take the nearest entry: everything below C3 is an open tone, everything above D sharp 3 a bass tone.

## 3. Drive and a room

A struck skin is peaky: its first few milliseconds are far louder than what follows, and the slap's more than any. A soft clipper after the skin rounds those peaks off as a microphone preamp pushed a little does, so the patch can be as loud as the others without its peaks clipping. The clipper's output can never pass full scale, so the voice sum's dB after it sets the patch's loudness and its highest peak at once. A conga is one drum, so the patch is mono with retriggering: each stroke lands on the skin as the last left it, and a muted stroke or a slap after an open tone stops it, as the hand on the real skin does. A short room after the voice sum puts the drum in a space.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 "skin drive"
set "skin drive" drive 22
set "voice sum" dB 7
mono retrigger
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 0.7
set room mix 0.08
```

## 4. Macros

The ring macro lengthens the open and bass tones only, by adding to their entries in the decay map, so the slap and the muted tone stay stopped however loose the skin. Its modulation of the open tone is renamed, so the family can change how far it reaches. Longer tones overlap and add up, so the macro also takes the voice sum down by 3 dB at its top. Tuning is a macro whose range runs from -1 to 1 and rests in its middle, moving the skin from 40 Hz below its pitch to 40 Hz above. Drive pushes the soft clipper harder, flattening each stroke's front and bringing up its tail, and takes the voice sum down 8 dB as it does so, as the drum grows denser and louder. Room brings the room up and lengthens it, taking the dry drum down 3 dB so the two together stay as loud.

```calmsynth
insert macro free
rename "free macro1" ring
modulate ring value "stroke decay" "entry 1 out" 0 1.2
rename mod7 "open ring"
modulate ring value "stroke decay" "entry 4 out" 0 0.4
modulate ring value "voice sum" dB 0 -3
insert macro free
rename "free macro1" tuning
setting tuning macro 2
setting tuning range -- "-1 to 1"
modulate tuning value head frequency -40 40
insert macro free
rename "free macro1" drive
setting drive macro 3
modulate drive value "skin drive" drive 0 18
modulate drive value "voice sum" dB 0 -8
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 4
modulate "room amount" value room mix 0 0.3
modulate "room amount" value room decay 0 1
modulate "room amount" value "voice sum" dB 0 -3
save "patches/drum/Conga CL.calmsynth"
```

## 5. The family

Each starts from Conga and changes the drum, not the strokes: the same four keys play each.

### 5.1. Quinto

The quinto is the smallest of the three congas, tuned highest and played for the lead lines. Up to 294 Hz, and a shorter open tone, as a tighter skin rings less.

```calmsynth
load "patches/drum/Conga CL.calmsynth"
set head frequency 294
set "stroke decay" "entry 1 out" 0.6
save "patches/drum/Quinto CL.calmsynth"
```

### 5.2. Tumba

The tumba is the largest, tuned lowest, and its open tone rings longest.

```calmsynth
load "patches/drum/Conga CL.calmsynth"
set head frequency 175
set "stroke decay" "entry 1 out" 1.1
save "patches/drum/Tumba CL.calmsynth"
```

### 5.3. Bongo

A bongo is a small drum with a thin, very tight skin, played with the fingers. Up to 520 Hz, a shorter ring, the ring macro reaching less far, and the fingers harder than the conga player's hand.

```calmsynth
load "patches/drum/Conga CL.calmsynth"
set head frequency 520
set "stroke decay" "entry 1 out" 0.45
set "open ring" maximum 0.5
set "stroke hardness" "entry 1 out" 1600
set "stroke hardness" "entry 3 out" 1600
save "patches/drum/Bongo CL.calmsynth"
```
