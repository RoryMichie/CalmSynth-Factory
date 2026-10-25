# Shakers

A shaker is a container that rings and a filling that strikes it. Neither makes much sound alone: the container is silent until something hits it, and the filling is heard only through what it hits. The object-based kit builds both as real bodies, an object inside an object, and moves the container with a hand. This tutorial makes an egg shaker that way and then changes its container, its filling, and its motion to make a family. It has two ideas. The first is that the container sets the pitch and the filling sets the texture: a few beads are a rattle heard one by one, a few hundred grains are a hiss. The second is that the motion is the groove: a shaker shaken stroke by stroke from the keys plays the player's rhythm, and one shaken on and on by the hand plays the tempo.

Everything here is set to be heard in mono, as the microphones' spacing is 0. Only the reverb spreads its tail, and in mono that tail is narrower, not different: nothing in these sounds depends on stereo.

## 1. The kit

Remove the starting oscillator, WT1, and put the object-based kit before the voice sum's audio input. Its microphones are a spaced pair; at a spacing of 0 they are one point, and the kit is mono.

```calmsynth
new "Plastic Egg Shaker.calmsynth"
remove WT1
insert objects before "voice sum" audio
rename objects1 shaker
set shaker "microphone spacing" 0
```

## 2. The container

Object 1 becomes a placed egg shaker: the preset makes it a closed plastic shell 5 cm across with a wall 1.5 mm thick, ringing by 8 modes. It is moved to 0.6 m in front of the microphones at head height, where a hand holding a shaker would be, so the room's panels hear little of it. Its breaks are set to never: a container full of grains that is struck past its strength makes the kit fail outright, as this version of CalmSynth stands (it stops with an error in dsp/src/modal.rs), which in a host can take the host down with it, and a shaker has no need to break. The family keeps this, as each variation starts from this patch.

```calmsynth
setting shaker "object 1" placed
setting shaker "object 1 preset" "egg shaker"
set shaker "object 1 y" 1.6
set shaker "object 1 z" 1.2
setting shaker "object 1 breaks" never
```

A closed shell rings by its whole skin breathing in and out, and that ring frequency is the speed of sound in the wall's sheet over the shell's circumference, c over pi times its diameter. It hardly depends on the wall's thickness, and it falls in proportion as the shell grows. For a stiff plastic sheet c is about 1600 metres a second, which puts a 5 cm egg near 10 kHz; the egg's modes, as measured with `partials` once it is filled, crowd from 6.8 to 11 kHz, and its spectrum's centroid is at 10.4 kHz. Double its size, to 10 cm, and the prediction is half, 5 kHz; measured, the centroid is 5.4 kHz. This is why small shakers are bright and big ones are dark, and it is the size macro below.

## 3. The filling

Object 2 goes inside object 1 with the shaker beads preset: five plastic beads 4 mm across, each worked as a body of its own, and only a quarter round, so that they tumble rather than roll. Launcher 1's hand holds the shell instead of striking it, and its motion is there and back, its default: a stroke out of 3 cm as a key goes down, at a speed between the launcher's slowest and fastest by the velocity, and a stroke back as the key comes up. The stroke is upward, as the launcher's elevation is 90 degrees.

```calmsynth
setting shaker "object 2" "inside an object"
setting shaker "object 2 preset" "shaker beads"
setting shaker "launcher 1 hand" holds
```

Five beads are a rattle. Each stroke throws them at the shell's wall one after another, and each bounces, so a stroke is a scatter of separate ticks that goes on for about 0.45 seconds before the beads settle. Played as eighth notes, each held for a sixteenth, at the kit's level as it comes, it reads -36.8 LUFS short-term with a true peak 20 dB over that: it is nearly all ticks and little in between. Sixteen beads, the most there can be, add only 1.7 dB. Listen for each bead, and for the rattle dying away after the stroke.

The beads become grains. A grain cloud is worked together, up to 5000 of the object at once, thrown from wall to wall when the container is shaken, and silent at rest. Three hundred of the same 4 mm beads, as a cloud with no beads besides, are an egg shaker's hiss.

```calmsynth
set shaker "object 2 count" 0
set shaker "object 2 grains" 300
```

The same phrase now reads -26.3 LUFS, 10 dB louder. Sixty times as many ticks adding as noise does would be 18 dB louder; the cloud falls 8 dB short of that, and the likeliest reason is that its grains spend much of each stroke striking one another, which clicks quietly, rather than the shell. More grains are louder still until they no longer fit: 1000 are 3.7 dB louder than 300, but 3000 are 0.5 dB quieter, as the kit makes them smaller to fit and lighter for it. A stroke's sound is shorter too, 0.27 seconds to fall 60 dB where the beads took 0.45, as a cloud loses its energy to its own collisions, the way a bag of sand lands dead. Listen for a short, even "chk" at each stroke instead of ticks.

The grains' size matters far more than their number, as a grain's blow goes by its mass, its size cubed: grains 2 mm across read -44.8 LUFS, and 7 mm -19.3. Their roundness, which matters for a marble rolling in a bowl, hardly matters in a cloud: from 0 to 1, a single stroke's level moves by 1.6 dB and its length not at all.

## 4. The motion

Each key is a stroke out and its release a stroke back, so the shaker plays what the hand on the keyboard plays. Two things make it groove. The velocity is the stroke's speed, from 0.5 metres a second at the softest to 4 at the hardest, evenly in ratio, and the shaker's level goes by it: from velocity 0.2 to 1, the phrase spans 20 dB, about the speed's ratio to the power 1.4. Accents are velocity. And the release is the back stroke, so the length of a note is where the off-beat falls. Eighth notes held for exactly a sixteenth are straight sixteenths; held a third longer, the back strokes come 42 ms later, measured, as much as the hold was lengthened, and the sixteenths swing. The grains take a moment to cross the shell, so the out stroke is heard 16 ms after its key and the back stroke 9 ms after its release; play a little ahead of the beat.

The hand's other motion, on and on, shakes back and forth at the hand rate for as long as a key is held, and with the kit's tempo sync on it follows the host: a hand rate of 8 at 120 beats a minute is sixteenths. Seed Gourd in the family plays that way. It has a catch that is the physics of every shaker: grains resting on the shell's floor leave it only when the shell's downward acceleration is more than gravity's, so a stroke too short for its rate is silent. At 8 strokes a second, 4 cycles, the stroke's acceleration is 1 g at an amplitude of 1.55 cm, which predicts silence below a stroke of 3.9 cm at velocity 0.8; measured, it is silent up to 4.2 cm and sounding from 4.6, rising 16 dB from there by 6 cm.

## 5. Level and room

A shaker is all attack, and its true peak stands about 18 dB over its short-term loudness, so its level is set by the peak: the kit's level of 4.3 dB puts the true peak at -4.4 dBTP and the phrase at -22.8 LUFS short-term. It can be no louder without clipping. A small, short reverb follows, dry enough to mix.

```calmsynth
set shaker level 4.3
insert reverb before master audio
rename reverb1 room
set room mix 0.1
set room decay 1.2
set room "pre-delay" 0.008
```

## 6. Macros

The first macro, size, grows the shell from 5 cm to 10 cm, and by the ring frequency its brightness falls from 10.4 to 5.4 kHz: from an egg to something the size of a big maraca's head, darker and a little quieter, by 3 dB. The second, space, opens the room.

```calmsynth
insert macro free
rename "free macro1" size
modulate size value shaker "object 1 size" 0 5
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.3
modulate space value room decay 0 2
save "patches/objects/Plastic Egg Shaker CL.calmsynth"
```

## 7. The family

Each starts from Plastic Egg Shaker and changes its container, its filling, or its motion.

### 7.1. Rice Tin

The tin can preset is a tube, an aluminium can 7 cm across with a wall 0.3 mm thick, and a tube rings a different way from a shell: its wall bends into an oval, a three-lobed shape, a four-lobed one, and so on, each the n-th lobing of a ring. A ring's modes go as the wall's thickness over its radius squared, times n(n squared less 1) over the root of n squared plus 1; for aluminium that predicts the lowest at 163 Hz and the next at 2.83, 5.42, 8.77, and 12.87 times it. Measured with `partials` the can rings at 162.9, 460.7, 883.2, 1428, and 2096 Hz: the prediction to within a few cents. So a thin, wide tin rings low and a thick, narrow jar high, and a shaker made of either has a pitch. The rice preset is 300 rice grains, 3 mm and not round. Left as aluminium rings, the can's lowest mode rings for 23 seconds and every stroke piles onto a drone; the hand holding it damps it to 1.5 seconds.

```calmsynth
load "patches/objects/Plastic Egg Shaker CL.calmsynth"
setting shaker "object 1 preset" "tin can"
setting shaker "object 2 preset" rice
set shaker "object 1 decay" 1.5
set shaker level 1.7
save "patches/objects/Rice Tin CL.calmsynth"
```

Listen for a tinny ring under the rice, near E3, and for the can's higher modes clanging at each stroke. The size macro widens the can, and by the ring law it rings lower as the square of its width: at the macro's top the can is 12 cm across, predicted to ring at 55.5 Hz, and measured at 55.8 Hz, and the phrase is 8 dB quieter there.

### 7.2. Shot Jar

The glass jar preset is a tube of glass 8 cm across with a wall 3 mm thick and a heavy base, 30 percent of its mass. Ten times the can's wall puts it about ten times higher by the same law, less for its width and for glass: 1189 Hz predicted, 1254 Hz measured, and its next modes at 3545 and 6802 Hz, the same 2.83 and 5.42 as the can's. The steel shot preset is 200 steel grains 2 mm across, nearly round. Shot is heavy for its size, so it strikes the glass hard, and the jar rings for over a second at each stroke, which fills between the strokes: its crest is 12 dB where the egg's is 18, and it reaches the loudness window.

```calmsynth
load "patches/objects/Plastic Egg Shaker CL.calmsynth"
setting shaker "object 1 preset" "glass jar"
setting shaker "object 2 preset" "steel shot"
set shaker level 17.6
save "patches/objects/Shot Jar CL.calmsynth"
```

Listen for a bright glassy chime, nearly a pitch, a little sharp of D#6, under a hard metallic hiss.

### 7.3. Seed Gourd

A gourd is a dried shell, here a shell of oak 10 cm across with a wall 3 mm thick, filled with the dried seeds preset: oak grains 6 mm across, rounder than rice. Oak as the kit has it rings this shell at 9 kHz, far brighter than a dried gourd, whose skin is a softer stuff than oak, so its stiffness is multiplied by 0.4. The ring frequency goes as the root of the stiffness, which predicts 0.63 times 9 kHz, 5.7 kHz; measured, the shell's modes crowd at 5.79 kHz. The preset's 80 seeds become 250, a fuller gourd. It is shaken on and on: hold a key, and the hand shakes it at the hand rate of 8 strokes a second, with tempo sync on so that these are sixteenths at any tempo. The stroke is 16 cm, which at velocity 0.8 is a stroke of 12.8 cm and an acceleration of 4 g at 120 beats a minute, well over the 1 g that the seeds need. Played upward against gravity, the strokes are not even: the seeds are thrown up and fall back, and their hits come 98 and 152 ms apart by turns, a lilt of its own.

The egg shaker preset is cleared first. A preset is kept in the patch as a setting, and is applied again when the patch is loaded, which puts back the shape, material, and modes it sets over any change made to them after it; with the preset at none, the oak stays oak. A bigger gourd's loudest moments are louder, by about 1.7 dB over the size macro's travel, and they decide its level, so the size macro also takes 4 dB from the level as it goes.

```calmsynth
load "patches/objects/Plastic Egg Shaker CL.calmsynth"
setting shaker "object 1 preset" none
setting shaker "object 1 material" oak
set shaker "object 1 size" 10
set shaker "object 1 thickness" 0.3
set shaker "object 1 stiffness" 0.4
setting shaker "object 2 preset" "dried seeds"
set shaker "object 2 grains" 250
setting shaker "launcher 1 motion" "on and on"
set shaker "launcher 1 stroke" 16
setting shaker "tempo sync" on
set shaker level 7.9
modulate size value shaker level 0 -4
rename mod4 "size trim"
save "patches/objects/Seed Gourd CL.calmsynth"
```

Hold one key for a groove; the velocity of the note sets how far the hand moves for as long as it is held. Tempo sync has a catch here, which is the gravity threshold again. The acceleration goes as the square of the hand's rate, so at half the tempo it is a quarter, 1 g, and the seeds should stop flying. Measured, the gourd reads -21.8 LUFS short-term at 120 beats a minute, -24.4 at 100, -27.9 at 80, -34.6 at 70, and is silent at 60. Faster, it is louder: at 140 it reads -20.2 with its true peak at -2.3 dBTP, and at 175 -16.7 with its true peak at +0.3, over full scale, so above about 130 turn the kit's level down by the difference. Between about 90 and 130 it is a usable groove as it is; slower, lengthen the stroke, as a player shakes harder at a slow tempo. The size macro moves the shell's ring from 5.8 kHz down, and the brightness from 9.3 to 6.9 kHz.

### 7.4. Marble Bowl

A single glass marble, 1.6 cm, inside the singing bowl preset, a brass bowl 16 cm across, mouth up. The hand moves the bowl sideways, its elevation 0, 6 cm. A marble is perfectly round, so it rolls round the bowl after each stroke instead of tumbling to a stop: held, it rolls on, and the bowl, ringing at 264 Hz and its ring modes 2.83 and 5.42 times that, hums under it for as long as the key is down. Measured in 200 ms windows, the round marble's rumble holds its level from the stroke to the release 1.8 seconds later; made a fifth round, at a roundness of 0.2, it slides to a stop, its rumble 10 dB down 1.4 seconds after the stroke. Let go, the bowl comes back and the marble clatters.

A single marble is a single body, and where it strikes the bowl next is chaos: any change to the bowl moves its loudest moment by several dB, by chance. Swept over the size macro, its true peak wandered over 10.6 dB and its loudness over 6.7 dB with no order to it, so here the size macro goes, and space becomes the first macro.

```calmsynth
load "patches/objects/Plastic Egg Shaker CL.calmsynth"
setting shaker "object 1 preset" "singing bowl"
setting shaker "object 2 preset" "glass marble"
set shaker "object 2 count" 1
set shaker "launcher 1 elevation" 0
set shaker "launcher 1 stroke" 6
set shaker level -6.7
remove size
setting space macro 1
save "patches/objects/Marble Bowl CL.calmsynth"
```

Its phrase is two notes held for 1.5 seconds each. Listen for a rolling rumble and a soft hum near C4 while the key is held, and a brighter clatter at the release.
