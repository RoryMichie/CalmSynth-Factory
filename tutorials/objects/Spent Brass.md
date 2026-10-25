# Spent Brass

The object-based kit has a preset for the empty case of a 9 mm round, and it rings very close to the real thing. This tutorial builds that casing again from its measurements instead of the preset, so that any other casing can be built the same way from a ruler and a table of metals, and its ring worked out on paper before it is played. Two ideas, each useful alone. The first is the throw launcher with an object that is launched only: every note makes a fresh casing and tosses it onto the floor, where it bounces, rolls a little, and comes to rest among the others. The second is building an object from its real dimensions: a casing is a thin tube, a thin tube rings by bending into an oval, and the pitch of that ring follows from its width, its wall, and its metal.

## 1. A casing from its measurements

Remove the starting oscillator, WT1, and put the kit before the voice sum's audio input, named room, as it is one. Object 1 is launched only: it is never in the room until a launcher makes one, and then it is a new one every time.

A 9 by 19 mm case is about 9.6 mm across at its mouth and 19 mm long, so it is twice as long as it is wide, which is exactly the proportion of the kit's tube; it is the one casing the kit fits without a stand-in. Its size is its width, 1 cm. Its thickness is its wall at the mouth, about 0.3 mm, which is 0.03 cm. Its end is the share of its mass in the solid head, where the primer and the rim are, here 0.6. Tuned is off, so that the size sets the pitch rather than the key.

```calmsynth
new
remove WT1
insert objects before "voice sum" audio
rename objects1 room
setting room "object 1" "launched only"
setting room "object 1 shape" tube
setting room "object 1 material" brass
setting room "object 1 tuned" off
set room "object 1 size" 1
set room "object 1 thickness" 0.03
set room "object 1 end" 0.6
```

The end can be checked by weight. A brass tube 1 cm across, 2 cm long, and 0.03 cm thick holds 0.19 cubic centimetres of brass, 1.6 grams at 8.5 grams a cubic centimetre; if that is 40 percent of the case, the whole is 4.0 grams, and a real 9 mm case weighs about 4 grams. With the weight right, it bounces and settles as heavily as the real one. Building it by hand rather than from the kit's 9 mm casing preset also keeps it what it was made: a preset is kept as a setting and applied again each time the patch is loaded, so a shape, material, or number of modes changed after choosing one is lost on loading, while size, thickness, and the other inputs keep. To change those after a preset, set the preset back to none first, and check with show after loading.

## 2. The ring on paper

A thin ring's lowest way of ringing is to squash into an oval and back, its wall bending. The textbook formula for a ring's bending modes gives the frequency of the oval as 0.123 times c times the wall over the radius squared, where c is the square root of the metal's stiffness over its density: about 3600 metres a second for brass, 5000 for steel. The 0.123 is the formula's numbers for the two-lobed oval: 6 over the square root of 5, over 2 pi, over the square root of 12. In centimetres and hertz, brass is 44,400 times the wall over the radius squared, steel 62,200.

For the 9 mm: a wall of 0.03 over a radius of 0.5 squared is 0.12, which predicts 5330 Hz. The patch at the end of this tutorial measures 5400 Hz, about 1 percent sharp, and every brass casing measured here came out 1 to 2 percent sharp, so the kit's brass is a little stiffer than the textbook's. That is the high, hard tink of brass on a range floor, between E8 and F8, above the top of a piccolo.

The formula says more. Pitch goes as the wall over the radius squared, so doubling the wall doubles the pitch, and doubling the width with the same wall drops it two octaves; doubling both, the same shape twice as big, drops it one octave. That last is what lets the key pick the calibre in the family below. The ring's overtones measured at 5.4, 12.8, and 23 times its lowest, which are the four-, six- and eight-lobed shapes of the same formula; the odd shapes it also gives, three and five lobes at 2.8 and 8.4 times, did not show in any casing measured. For the 9 mm, everything above the oval is above hearing anyway.

## 3. The throw

The launcher throws instead of striking. Its x, y, and z are where the hand is, in metres from the room's south-west corner at the floor; the default room is 5 by 4 by 3 metres, with the listener at 2.5 east, 1 north, and 1.2 high, facing north. The hand here is 1.5 metres in front of the listener at seated head height, tossing east, 30 degrees up. The microphone spacing is 0, so both microphones are at one point and hear the same direct sound; what is left in the sides is the room's tail, which sums to mono without losing anything.

```calmsynth
setting room "launcher 1" throw
set room "launcher 1 x" 2.5
set room "launcher 1 y" 2.5
set room "launcher 1 z" 1.2
set room "launcher 1 direction" 90
set room "launcher 1 elevation" 30
set room "launcher 1 fastest" 3
set room "microphone spacing" 0
```

The speed goes between the slowest, 0.5 metres a second, and the fastest by velocity, evenly in ratio, so velocity 0.8 throws at 0.5 times 6 to the 0.8, 2.1 metres a second: 1.05 of that upward. Falling 1.2 metres from there takes 0.61 seconds and lands at 4.96 metres a second. Measured with the floor's hit outputs tapped, the casing lands at 0.615 seconds at 4.94. Its next bounce comes 0.67 seconds later at 3.28, so the floor kept two thirds of the speed, and the gap is twice that speed over gravity, as a ball's is.

That half second between the key and the sound is the fall itself. It is right for a casing thrown from a hand, and useless for playing. The launcher's throw starts setting can instead put the casing just short of what it would hit, already moving, so that it lands as the key goes down. Thrown 75 degrees downward, between 1 and 6 metres a second, the velocity becomes the height it fell from: a fall from a height h lands at the square root of 2 g h, so velocity 0.8 measured 4.13 metres a second, a fall of 87 cm; velocity 1 measured 5.9, nearly 1.8 metres; velocity 0.3 measured 1.7, about 15 cm. A soft note is a casing dropped from the hand, a hard one from head height.

```calmsynth
setting room "launcher 1 throw starts" "short of what it hits"
set room "launcher 1 elevation" -- -75
set room "launcher 1 slowest" 1
set room "launcher 1 fastest" 6
```

## 4. The floor

The floor matters as much as the casing. Every blow keeps the lesser of the two materials' bounce, and what the floor takes from the blow it does not give back as sound. Dropped from the hand, the casing measured like this on each floor. On the kit's default oak, 8 bounces over 2 seconds. On concrete, 7, its first rebound keeping 0.65 of the speed, 3 dB louder than oak: concrete is heavy and hard and gives the brass all of its blow back. On steel or glass, brass keeps its own, higher bounce, and the casing went on bouncing for nine seconds, 19 times, 4 dB louder again, a long skittering clatter. On carpet, it hit twice and was 34 dB quieter than on concrete: the carpet takes the blow before the brass can ring. The range floor is concrete.

```calmsynth
setting room floor concrete
```

## 5. Where the casings lie

A casing does not roll far: its heavy end swings it round in an arc and it stops. The kit's roundness says how far a thing rolls; at 1, the casing rolled away for 9.5 seconds, a long rattle across the floor, and at 0.4, as the preset has it, it came to rest within 2 seconds. Lying where they land, the casings are struck by the next ones: over the phrase the check plays, 43 hits measured against 36 on the floor, 7 of them brass on brass, and the phrase 4.5 dB louder for it. A spread of 15 degrees scatters each throw a little, so no two land alike and fewer land on the pile.

```calmsynth
set room "launcher 1 spread" 15
set room "object 1 roundness" 0.4
```

## 6. Level and macros

As it is, a heavy casing is louder than a light one, as it would be: over the phrase, a casing 4 cm across measured 13 dB louder than the 9 mm. Loudness even holds every object to within a few dB whatever its size and material, which the calibre macro below needs; harder blows are still louder. The kit's audio comes from its shared half, so its own level input sets the level, by the true peak: the first contact of brass on concrete is a sharp spike, so the phrase reads about -18 LUFS short-term with the peak near -5 dBTP.

```calmsynth
setting room "object 1 loudness" even
set room level 14
```

The first macro, calibre, makes the casing bigger with its proportions kept: it adds up to 3 cm to the size and 0.09 cm to the wall together, so at its end the casing is four times the 9 mm in every measure. The formula says the pitch then falls as one over the size: at half travel, 2.5 cm, it predicts 2130 Hz, and measured 2160; at the end, 4 cm, 1330 Hz, measured 1350. A bigger casing still hits harder, so the macro takes 4 dB off the level as it goes. The second macro, space, raises the room's tail by 12 dB and takes 3 dB off the level, so the room comes up around the brass rather than over it.

```calmsynth
insert macro free
rename "free macro1" calibre
modulate calibre value room "object 1 size" 0 3
rename mod1 "calibre size"
modulate calibre value room "object 1 thickness" 0 0.09
rename mod1 "calibre wall"
modulate calibre value room level 0 -4
rename mod1 "calibre level"
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room reverb 0 12
rename mod1 "space tail"
modulate space value room level 0 -3
rename mod1 "space level"
save "patches/objects/Spent Brass CL.calmsynth"
```

Its ring can be checked against the prediction with partials, which lists each partial's frequency and how long it rings.

```calmsynth
partials --notes "C4:2" --count 6
```

## 7. What the kit cannot build

A tube is always twice as long as it is wide; there is no length. The 9 mm is right by luck, and a rifle case five widths long becomes a short, fat stand-in of its own width and wall. Its ring, which is set by the width and the wall, is still right, since an oval ring does not depend on how long the tube is; what is lost is the tube's length modes and some of its weight, which the end can make up.

There is no lead. Lead is 1.44 times as dense as steel and about 0.08 times as stiff, and it hardly bounces, so a musket ball can be faked as a steel ball with density 1.44, stiffness 0.08, bounce 0.25, and decays of 0.01 and 0.005 seconds. Measured against a plain steel ball of the same 1.27 cm, the fake lead bounced twice where the steel bounced four times, its second hit at 1.25 metres a second against 2.75. The sound of the first blow was the same: both a short, bright burst between about 10 and 16 kHz, gone within a fifth of a second, with the same partials at 11.3 and 12 kHz. So the fake is a lead ball's bounce, not its dull sound.

A solid ball is heard by its knock, and as it is the knock measured very quiet: either ball, dropped like the casing, was 31 to 35 dB under it. Loudness even overcorrects: an even ball measured 13 dB louder than the even casing, and nearly all of that is the knock, since taking the knock down by 40 dB took the ball down by 16. A ball wants its own level, and its knock input is the first thing to set.

## 8. The family

Each starts from Spent Brass and changes the casing, the place, or how the size is chosen. In the first three, the calibre macro is set to take the casing up to two and a half times its own size, its proportions kept, unless said.

### 8.1. 50 BMG Casing

The .50 BMG's case is about 20.4 mm across at its base and 99 mm long, so the kit's casing is a stand-in 2.04 cm across with a wall of 0.08 cm, its head as heavy a share as the 9 mm's. The formula predicts 44,400 times 0.08 over 1.02 squared, 3410 Hz, and it measured 3450: a lower, fuller ring than the 9 mm's, a little more than a fifth down, landing with more weight. The phrase reads about -21 LUFS short-term, held down by its true peak.

```calmsynth
load "patches/objects/Spent Brass CL.calmsynth"
set room "object 1 size" 2.04
set room "object 1 thickness" 0.08
set "calibre size" maximum 3.06
set "calibre wall" maximum 0.12
save "patches/objects/50 BMG Casing CL.calmsynth"
```

### 8.2. 106 mm Casing

A 106 mm round's case, taken as steel 12 cm across with a 1.5 mm wall and 30 percent of its mass in its base. Steel's figure is 62,200, so the prediction is 62,200 times 0.15 over 6 squared, 259 Hz, and the ring measured 272 Hz, near C sharp 4, with its overtones at 1460, 3480, and 6310 Hz. Struck this hard, the ring starts sharp and falls to pitch as it dies, as a gong's does, so its lowest partials measured anywhere from 235 to 365 Hz over a drop: a big, wobbling clang and the thud of a kilo and a half of steel on concrete. The calibre macro goes to one and a half times, as at twice it is too heavy to keep the peak in hand, and takes 8 dB off the level as it goes.

```calmsynth
load "patches/objects/Spent Brass CL.calmsynth"
setting room "object 1 material" steel
set room "object 1 size" 12
set room "object 1 thickness" 0.15
set room "object 1 end" 0.3
set "calibre size" maximum 6
set "calibre wall" maximum 0.075
set "calibre level" maximum -- -8
save "patches/objects/106 mm Casing CL.calmsynth"
```

### 8.3. Shotgun Shells

A twelve-gauge shell's hull is plastic, about 2 cm across, with a brass head that the kit's end stands for. With the hull 0.062 cm thick and 65 percent of the shell's mass in its head, the ring measured 1240 Hz. Here the measurement comes first and the prediction after: 1240 over 0.062 gives the kit's plastic a figure of 20,000, under half of brass's, and with it the calibre macro's end, a hull 5 cm across with a 0.155 cm wall, is predicted at 20,000 times 0.155 over 2.5 squared, 496 Hz, and measured 494. The hull dies within a tenth of a second, so what is left is a hollow plastic tock with the click of the head in front of it, and the click is 28 dB over the phrase's loudness: the level is set by the true peak, and the phrase reads about -31 LUFS short-term. It is the quietest of the family, and turned up it would clip.

```calmsynth
load "patches/objects/Spent Brass CL.calmsynth"
setting room "object 1 material" plastic
set room "object 1 size" 2
set room "object 1 thickness" 0.062
set room "object 1 end" 0.65
set "calibre size" maximum 3
set "calibre wall" maximum 0.093
set room level 9.5
save "patches/objects/Shotgun Shells CL.calmsynth"
```

### 8.4. Moon Brass

The 9 mm on the Moon, where gravity is 1.6 metres a second squared. The first blow is the same, as the throw starts just short of the floor; every bounce after it goes six times higher and takes six times as long. The first rebound left at 3.07 metres a second and came down 3.86 seconds later, against a prediction of 2 times 3.07 over 1.6, 3.84; one note's casing measured seven hits over 10.5 seconds, so the phrase becomes a slow rain of brass with every casing still in the air. The ring is the 9 mm's, and so is the calibre macro, up to four times, with twice the level taken off as it goes, as the slow bounces let more casings ring at once.

```calmsynth
load "patches/objects/Spent Brass CL.calmsynth"
set room gravity 1.6
set room level 15
set "calibre level" maximum -- -8
save "patches/objects/Moon Brass CL.calmsynth"
```

### 8.5. Casing Scale

The key picks the calibre. A function turns the key into a size in centimetres, 1.29 times 2 to the power of the keys below C5 over 12, so each octave down doubles the casing; the same function sets the wall at 3 percent of the size, the 9 mm's proportion. With the shape kept, the pitch goes as one over the size, an octave for every octave, and the 1.29 cm at C5 is chosen to ring at C8, so every key rings its own note three octaves up. Measured, C2 rang 522.5 Hz against C5's 523.3, C3 1045 against 1047, C4 2092 against 2093, G4 3133 against 3136, C5 4184 against 4186, and C6 8370 against 8372: in tune to within 4 cents from C2 to C6, from a 10 cm casing to a 6 mm one, none of them a real calibre. The size is held between 0.5 and 16 cm, so below about F1 every key is the 16 cm casing and above about E6 the 0.5 cm one.

The function's x is the key brought to 0 to 1 over the whole keyboard, so 127 times x less 69 is the key, with A4 at 0. Heavier casings are louder even with loudness even, about 2 dB an octave measured, so the key also takes 2 dB an octave from each casing's own level as it goes down. The calibre macro goes, as the key does its work now, and its level with it; space becomes the first macro. Its phrase climbs from C2 to C6, so the check hears every size, and the level is set by its true peak, where the big casings land on one another: the phrase reads about -21 LUFS short-term. Repeated low notes pile 10 cm casings on 10 cm casings and peak higher than the phrase does.

```calmsynth
load "patches/objects/Spent Brass CL.calmsynth"
remove calibre
setting space macro 1
set room "object 1 size" 0
set room "object 1 thickness" 0
insert function free --name "calibre key"
setting "calibre key" formula "min(16, max(0.5, 1.29 * 2 ^ ((72 - 127 * x) / 12)))"
modulate note key "calibre key" x 0 1
rename mod1 key
modulate "calibre key" out room "object 1 size" 0.5 16
rename mod1 "key size"
modulate "calibre key" out room "object 1 thickness" 0.015 0.48
rename mod1 "key wall"
modulate note key room "object 1 level" -- -11.5 9.7
rename mod1 "key level"
set room level 9
save "patches/objects/Casing Scale CL.calmsynth"
```
