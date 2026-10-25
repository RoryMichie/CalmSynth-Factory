# Singing Bowl

A bowl in the object-based kit is half a shell, open at its rim, with its mouth facing a way and air inside it. It can be struck like anything else, but a bowl is also the shape a hand does other things to: rubbed round its rim with a stick until it sings, rolled on with two soft mallets, set down, or clapped mouth to mouth against another. This tutorial has two ideas, each a patch. The first is a singing bowl that is struck and then rubbed, and the craft in it is finding the narrow band of stick speed and pressure where the rub brings the bowl up to sing; outside it the bowl never comes up at all. The second is the coconut clop of a Foley stage, two coconut halves clapped together, where the sound is mostly the air trapped between them, and the hand's weight decides whether that air speaks. The family rubs a wine glass, rolls a tremolo on the bowl, walks the coconut over a board, and spins a steel lid on the floor.

## 1. The bowl

Remove the starting oscillator, WT1, and put the kit before the voice sum's audio input. Its first object is one for each key. The singing bowl preset makes it a brass bowl 16 centimetres across with a 4 millimetre wall, mouth up, ringing by six modes, and untuned, so its size sets its pitch.

```calmsynth
new "Singing Bowl.calmsynth"
remove WT1
insert objects before "voice sum" audio
rename objects1 bowl
setting bowl "object 1 preset" "singing bowl"
partials --notes "C4:1" --tail 6 --count 10
```

Struck, it measured 264 Hz, with its next long-ringing modes at 748 Hz and 1434 Hz, 2.83 and 5.42 times the lowest. Those are the ratios Rayleigh worked out for a thin hemispherical shell flexing into two, three, and four waves round its rim, where each mode goes as n times (n squared minus 1) over the square root of (n squared plus 1): 2.83 and 5.42 exactly. That is why a singing bowl sounds like a bell with no strike note, a low hum and two clear, unrelated tones above it. Brass rings long: the lowest mode took 21 seconds to fall 60 dB, the second 7, the third 4.

Untuned, every key plays that one bowl: C3, C4, and C5 all measured 264.3 Hz. A preset also holds the settings it made while it is chosen; set one of them and the command line says nothing changed, and it is applied again whenever the patch is loaded, so a change made under it would be lost on the next load even where it took. Setting the preset back to none keeps everything it made and frees them, and then the bowl can be tuned, each key's bowl sized so its lowest mode is the key: C3 measured 130.8 Hz, C4 261.6, G4 392.0, C5 523.2. A tuned bowl's size follows the square root of its pitch, as a shell of fixed wall rings as its thickness over its radius squared, so C5's bowl is about 11 centimetres across and C3's 23.

The microphones are made coincident, both at one point, so nothing below depends on stereo: the swell of the singing bowl is in the bowl, not between the speakers, and it holds in mono.

```calmsynth
setting bowl "object 1 preset" none
setting bowl "object 1 tuned" on
setting bowl microphones coincident
```

## 2. The strike

The first launcher already strikes each key's bowl. It strikes here with a felt ball, as a padded singing bowl mallet does, silenced, because a felt ball rings by itself and that ringing was the patch's highest peak. The strike point moves to 0.5. At the kit's 0.3 the bowl's 2.83 mode measured 10 dB over its lowest, a glassy clang, and at 0.5 it measured 21 dB under: the mallet lands where the three-wave mode has a still point, and the stroke is the bowl's own low note.

```calmsynth
setting bowl "launcher 1 striker material" felt
setting bowl "launcher 1 striker sound" silent
set bowl "launcher 1 strike point" 0.5
```

## 3. The rub

The second launcher rubs. A rubbing hand presses a stick of the striker material on the rim and draws it round while the key is held, at the speed the velocity gives. It does not strike: the stick's friction catches the rim and lets it go, over and over, once a cycle, the way a bow works a string. Each catch puts back a little of what the bowl lost, so the bowl comes up over a second or more. Here the stick is oak, as the turned wooden puja of a real bowl is, pressed at 20 newtons, about two kilograms leaning on it, and drawn at 0.1 metres a second for the softest note and 0.2 for the hardest; velocity 0.8 draws it at 0.174.

```calmsynth
setting bowl "launcher 2" strike
setting bowl "launcher 2 hand" rubs
setting bowl "launcher 2 striker" stick
setting bowl "launcher 2 striker material" oak
set bowl "launcher 2 pressure" 20
set bowl "launcher 2 slowest" 0.1
set bowl "launcher 2 fastest" 0.2
```

Struck first, the rub has something to catch. Rubbed alone, C4 was still 8 dB under its full song after 3 seconds; struck and rubbed it was within 1 dB at 3 seconds, and G4 within 1 dB at 2 seconds against 10 dB under. That is why players strike, then circle.

Listen for the swell once the bowl is singing: the level rises and falls by 8 to 14 dB, a slow wah, steady as the hand. The stick drags the bowl's two-wave shape round with it, and the shape has four loud lobes round the rim, so a microphone standing still hears four swells for each time round. A tuned C4 bowl is 16.1 centimetres across, its rim 0.505 metres round, so at 0.174 metres a second the stick goes round 0.34 times a second, and four swells make 1.38 a second. It measured 1.35. G4's smaller bowl predicted 1.69 and measured 1.69. The swell is heard in mono; it is not panning.

## 4. The sweet spot

The rub is the part of this kit most easily made silent, and sweep is how to find where it sings. Each line below plays one held C4 at velocity 1, so the speed is the fastest input's, over a range of speeds or pressures.

```calmsynth
sweep --velocity 1 --notes "C4:6" --tail 1 --measure loudness --spacing ratio --steps 9 bowl "launcher 2 fastest" 0.04..0.64
sweep --velocity 1 --notes "C4:6" --tail 1 --measure loudness --spacing ratio --steps 9 bowl "launcher 2 pressure" 1..40
```

At 20 newtons the loudest song was at 0.16 to 0.23 metres a second, about -34 LUFS, and at 0.32 it fell 17 dB, and further at 0.45: too fast and the stick never catches, only skates. At 10 newtons the best speed was 0.08, and 0.16 was already 14 dB down; at 40 newtons it was 0.32, and 5 dB louder than the best at 20. So the speed the bowl can take grows with the pressure, about in proportion, and a firmer press is a louder song. Too light is as bad as too fast: at the kit's own speeds, 0.5 to 4 metres a second, the bowl never came up at any pressure, and at 0.08 metres a second it needed more than 6 newtons to come up at all, measuring -85 LUFS at 4 newtons and -44 at 10. Slow and pressed is the rule, and the edge is a cliff, not a slope, so set the speed a little under where the sweep peaks.

The sweet spot moves with the key, too. At 20 newtons C3's bowl sang best at 0.11 metres a second and fell away by 0.23, while C5's was still rising at 0.32. The 0.1 to 0.2 here suits C4 to G4 best; for a bass bowl, slow the stick, which the first macro does.

## 5. Level and room

The kit's own level input lifts everything it hears by 16 dB, and a small plain reverb follows. The phrase of three held notes, C4, G4, and E4, four seconds each, measured -15.5 LUFS short-term with its true peak at -9 dBTP; the strike is soft and the song is steady, so there is room above.

```calmsynth
set bowl level 16
insert reverb before master audio
rename reverb1 room
set room mix 0.15
set room decay 2.5
```

## 6. Macros

The first macro, circle, slows the stick to a quarter of its speed and a little over: at 1, velocity 0.8 draws it at 0.052 metres a second. The swell slows with it, from 1.35 a second to 0.88 at the middle of the macro and 0.40 at the end, which predicted 0.89 and 0.41, and the song is quieter for the slower stick, so the macro lifts the level by 5 dB as it goes. The second macro, space, opens the room.

```calmsynth
insert macro free
rename "free macro1" circle
modulate circle value bowl "launcher 2 slowest" 0 -0.07
modulate circle value bowl "launcher 2 fastest" 0 -0.14
modulate circle value bowl level 0 5
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.2
modulate space value room decay 0 3
save "patches/objects/Singing Bowl CL.calmsynth"
```

## 7. The coconut clop

A Foley artist's horse is two coconut halves, one in each hand, clapped together mouth to mouth. Inside, the air of the two halves is closed in a ball, joined to the outside only by the slit where the rough rims fail to meet. That is a Helmholtz resonator, a jug whose neck is the slit, and its air bounces on the slit as a mass on a spring: narrower, and the air rings lower. That low, hollow ring is the clop, and the shell's own knock is a tock above it.

Make a new kit. The first object is launched only, made for each note and held in the hand as the striker; the second is placed, mouth up, the half that is struck. Both are the coconut half preset: oak, 11 centimetres across, a 6 millimetre wall. The launcher strikes the second with the first, which leads with its mouth, so the two rims meet. Both rims are left open 3 millimetres on average, as a coconut's rough rim is.

```calmsynth
new "Coconut Clop.calmsynth"
remove WT1
insert objects before "voice sum" audio
rename objects1 coconut
setting coconut microphones coincident
setting coconut "object 1" "launched only"
setting coconut "object 1 preset" "coconut half"
setting coconut "object 2" placed
setting coconut "object 2 preset" "coconut half"
setting coconut "launcher 1 object" "object 2"
setting coconut "launcher 1 striker" "object 1"
set coconut "object 1 rim gap" 3
set coconut "object 2 rim gap" 3
```

## 8. A hand behind it

The striker mass input, where the striker is an object, is the mass of the hand behind it while it is held, and here it decides everything. Swept from nothing to 1.2 kilograms over the folder's phrase, with the kit turned 20 dB down to leave room, from 0 to 400 grams the clop measured -51 to -56 LUFS and bright, its centre 1.4 to 2.4 kHz: the half bounces off the other on its cushion of air, and only the shell tocks. At 600 grams it jumped to -38 LUFS with its centre at 471 Hz, and at 800 to -30 LUFS at 392 Hz. With enough weight behind it the rims meet and the air is shut in, and the ring of the air is most of what is heard: at 800 grams the loudest partial was 351 Hz, where the shell knocked alone rings at 975. Heavier still measured no better: at 1.2 kilograms, -38 LUFS. 800 grams is a hand with the forearm behind it.

```calmsynth
set coconut "launcher 1 striker mass" 800
sweep --notes "C4:0.5 D4:0.5 D#4:0.5 G4:0.5 D#4:0.5 D4:0.5 C4:0.5 C4:1" --measure loudness,brightness coconut "launcher 1 striker mass" 0,200,400,600,800,1200
```

The rim gap tunes the clop. With 800 grams behind it the air measured 265 to 283 Hz at a gap of 1 millimetre, 351 at 3, 433 at 6, and 532 at 12. That rises more slowly than the square root of the gap a jug with a fixed neck would give, because a wider slit is also a longer neck once its ends are counted; it is still the jug's rule, wider is higher. Listen for a clop that is all body at a tight rim and turns to a lighter, woodier knock as it opens.

A pressing hand, which holds the striker on until the key is let go, the dead stroke, kept the air shut longer, but each later note of the phrase measured 5 to 7 dB weaker than the first, so the hand here lifts, as a hand clapping coconuts does.

## 9. Level, room, and macros

A clop is a spike: at the kit's level the first contact of the two halves clipped the kit's output at full scale. At -10.4 dB the phrase peaks at about -4 dBTP and reads about -22 LUFS short-term, which is as loud as it can be without clipping. A short room follows. The first macro, open rim, opens both rims from 3 to 12 millimetres, raising the clop from 351 Hz to 532 Hz; the second opens the room.

```calmsynth
set coconut level -- -10.4
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 1.2
insert macro free
rename "free macro1" "open rim"
modulate "open rim" value coconut "object 1 rim gap" 0 9
modulate "open rim" value coconut "object 2 rim gap" 0 9
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.2
modulate space value room decay 0 2
save "patches/objects/Coconut Clop CL.calmsynth"
```

## 10. The family

The first two start from Singing Bowl, the last two from Coconut Clop.

### 10.1. Rubbed Wine Glass

A wine glass sung with a wet finger is the same rub on a lighter bowl: glass, its wall 1.5 millimetres, the stick a soft rubber fingertip, no strike, and a finger's press of 2 newtons. The glass is so light that a finger is enough. At C4 it measured -56 LUFS pressed at 1 newton and -16 at 2, a cliff between the two, where the brass bowl needed more than 6. Its speed is the bowl's: swept at 2 newtons it sang best at 0.16 metres a second, 8 dB down at 0.32, and was gone by 0.45, so the bowl's 0.1 to 0.2 stays. Both songs are nearly pure, the glass's 2.83 mode 47 dB under its note against the bowl's 43; what tells them apart is the start, as the glass has no mallet and fades in from nothing, and the glass's swell, which measured 12 dB deep but with no steady rate. The circle macro still slows the finger, and the glass still sings at its slowest.

```calmsynth
load "patches/objects/Singing Bowl CL.calmsynth"
setting bowl "object 1 material" glass
set bowl "object 1 thickness" 0.15
setting bowl "launcher 1" off
setting bowl "launcher 2 striker material" rubber
set bowl "launcher 2 pressure" 2
set bowl level 21
save "patches/objects/Rubbed Wine Glass CL.calmsynth"
```

### 10.2. Rolled Bowl Tremolo

A rolling hand strikes again and again while the key is held, its strokes by turns a little either side of the strike point and a little apart in time and force, as two mallets do. The felt mallet rolls on the bowl at 10 strokes a second and the rub is taken away; with the mallet silent, a roll's peaks sit only about 8 dB over its loudness, against 20 dB with the felt heard, so the level comes up 7 dB. The first macro becomes roll, which quickens the roll to 18 strokes a second, and the circle's modulations go, as there is nothing left to circle.

```calmsynth
load "patches/objects/Singing Bowl CL.calmsynth"
setting bowl "launcher 1 hand" rolls
setting bowl "launcher 2" off
set bowl "launcher 1 hand rate" 10
set bowl level 23
disconnect mod1
disconnect mod2
disconnect mod3
rename circle roll
modulate roll value bowl "launcher 1 hand rate" 0 8
save "patches/objects/Rolled Bowl Tremolo CL.calmsynth"
```

### 10.3. Hooves on a Board

The same held coconut, brought down on an oak board, 40 centimetres square and 2 thick, instead of on its other half. The air no longer speaks: the rim gap made no measured difference against the board, and the clop measured 14 dB quieter and its centre moved from 392 Hz to 1 kHz, the shell's tock and the board's knock, a horse on a wooden bridge rather than on a road. The level comes up to match, and as the rims no longer matter, the first macro becomes board, which thickens the board from 2 centimetres to 5: thin, the board's own ring measured as the note, 328 Hz; from 3 centimetres up the board is too stiff to ring under the blow and the shell's tock at 975 Hz is the note, a loose plank turning into a solid floor. Its phrase is a gallop.

```calmsynth
load "patches/objects/Coconut Clop CL.calmsynth"
setting coconut "object 2 preset" none
setting coconut "object 2 shape" plate
set coconut "object 2 size" 40
set coconut "object 2 thickness" 2
set coconut level 3.3
disconnect mod1
disconnect mod2
rename "open rim" board
modulate board value coconut "object 2 thickness" 0 3
save "patches/objects/Hooves on a Board CL.calmsynth"
```

### 10.4. Spinning Lid

A bowl turned over is a lid. This one is steel, 24 centimetres across, its wall 1 millimetre, thrown mouth down from 30 centimetres onto the oak floor, and left to spin on its rim for 2.5 seconds, ticking faster and faster as it settles and stopping dead, as a pot lid dropped on a kitchen floor does. With no spin the lid clanged once; spinning, it measured 12 dB louder, its loudest 2.5 seconds after the throw, just before it stops. The open rim macro becomes spin, the spin's length, from 2.5 seconds to 6. Each note is a fresh lid, so play it one note at a time.

```calmsynth
load "patches/objects/Coconut Clop CL.calmsynth"
setting coconut "object 2" off
setting coconut "launcher 1" throw
setting coconut "launcher 1 object" "object 1"
setting coconut "object 1 preset" none
setting coconut "object 1 material" steel
set coconut "object 1 size" 24
set coconut "object 1 thickness" 0.1
set coconut "object 1 mouth elevation" -- -90
set coconut "object 1 spin" 2.5
set coconut "launcher 1 y" 2.5
set coconut "launcher 1 z" 0.3
set coconut "launcher 1 elevation" -- -90
set coconut level -- -12.5
disconnect mod1
disconnect mod2
rename "open rim" spin
modulate spin value coconut "object 1 spin" 0 3.5
save "patches/objects/Spinning Lid CL.calmsynth"
```
