# Brick Room Bars

The object-based kit is a room as much as it is an instrument: its oak bars are struck in a room of chosen size and surfaces and heard by a pair of microphones standing somewhere in it, and every echo and the tail after them comes from that room. This tutorial leaves the bars and the mallet as the kit makes them and changes only the room and where it is heard from. Its two ideas are what the surfaces are made of, which sets how long the room rings and whether its tail goes bright or dark, and where the listener stands, which sets how much of what is heard is the bar and how much is the room. The two macros are the two gestures that follow from them: walking away from the bars, and making the room bigger.

Every number here was measured with `analyze` on the patch as the steps leave it, a single C4 at velocity 0.8 unless said otherwise. To hear the room alone, the bar's decay and top decay were set to 0.05 seconds for the measurement, which turns it into a click; that change is not kept, and the steps below never make it.

## 1. The kit as it comes

Remove the starting oscillator, WT1, and put the object-based kit before the voice sum's audio input. It is a studio 5 metres wide, 4 deep and 3 high. Object 1 is one oak bar for each key, middle C's 2.5 metres from the west wall and 2.5 from the south, 0.8 metres up, the other keys 3 cm apart to the east and west. Launcher 1 strikes each from above with a 3 cm rubber ball, 0.5 metres a second for the softest note and 4 for the hardest. The listener stands 1 metre from the south wall at 1.2 metres, a seated head, facing north toward the bars, so the bars are 1.55 metres in front of it.

```calmsynth
new
remove WT1
insert objects before "voice sum" audio
rename objects1 room
analyze --notes C4 --length 0.5
```

The walls and the ceiling are acoustic panels and the floor is oak, and the panels take nearly all the sound that meets them. A C4 sounds for 0.76 seconds until it is 60 dB down; with every surface open, no room at all, it sounds for 0.79. The room alone, the click, is gone in 0.17 seconds. So the kit starts out about as dead as a room can be: the bar is heard as it is, close and dry. That is a fair way to start, and it is the room the rest of this tutorial changes.

## 2. One ear, one point

The kit starts with a spaced pair, two microphones half a metre apart. Each key's bar is in a different place, so each reaches the two microphones by paths of different lengths, and where the difference is half a wavelength the two sides cancel when they are summed to mono. C6 is 24 keys above middle C, so its bar is 0.72 metres to the east, and its paths to the two microphones are 1.83 and 1.62 metres. At 1047 Hz that difference of 0.21 metres is 0.64 of a wavelength, which predicts a correlation between the two sides of -0.66 and a mono sum 7.6 dB quieter than either side. Measured, the correlation is -0.59 and the mono sum 6.5 dB quieter, the bar's upper modes and the floor's echo filling a little of the notch. Over C4 to C5 the mono sum loses only 0.9 dB on average, so the trouble is a key here and a key there, which is worse than an even loss: a scale goes uneven on a mono speaker, a phone, or a headphone summed to one ear.

A coincident pair is two directional microphones at one point, angled apart, so there is no difference of paths to cancel: the same C6 loses 0.5 dB in mono, and its sides still differ, with a correlation of 0.81. ORTF lost 3.2 dB, and a spacing of 0, two microphones at one point that hear every direction alike, 0.2 dB, with less of an image, a correlation of 0.91. The coincident pair is the one to keep, for a patch that has to hold up in mono. Being directional, it also hears what it faces louder than what is behind it, which section 4 uses.

```calmsynth
setting room microphones coincident
```

## 3. What the room is made of

A room's reverberation time, the time its sound takes to fall 60 dB, is to a good approximation Sabine's: 0.161 times the room's volume in cubic metres, over the area of its surfaces in square metres times the share of the sound each absorbs. This room is 60 cubic metres inside 94 square metres of surface. A hard, heavy surface such as brick or concrete absorbs about 2 or 3 percent of the sound that meets it, which predicts 3.4 to 5.1 seconds. With all six surfaces brick, the room alone rings for 3.5 seconds, and all concrete for 4.6, which are 2.9 and 2.2 percent absorbed. The kit's materials behave as the textbook ones do.

The surfaces fall into three kinds, and the kind decides the colour of the tail as well as its length.

* Heavy and hard: brick, concrete, and steel. They hardly move when the sound meets them, so they send nearly all of it back, at every pitch, and the tail is long and keeps its colour.
* Light and stiff: plaster, glass, and oak boards. A sheet of one is a mass on a spring, and the low frequencies shake it, which takes their energy out of the room; that is how a window lets the bass of a party through, and how a bass trap works. The treble it reflects. With all six surfaces plaster, the room alone rings for 1.0 seconds and its tail brightens as it goes, its centroid from 1.1 kHz at the stroke to 2.2 kHz three quarters of a second later.
* Soft and porous: carpet, foam, felt, and the acoustic panels. The air rubs against their fibres, which takes the treble and lets the bass by. All carpet rings for 1.1 seconds, and its tail darkens, from 1.0 kHz to 240 Hz a second later.

Oak bars are bright at the stroke and dark as they ring, since wood's high modes die first. Brick walls give them a tail that lasts, and the oak floor the kit has, with an oak ceiling to match, takes some of the bass and much of the time. The room alone now rings for 1.3 seconds, and its tail brightens from 0.9 kHz to 1.7 kHz a second after the stroke, as boards make it. Listen for the note dying dark while the room around it stays bright, a little air around a woody knock, and for the tail: the C4 now sounds for 1.2 seconds where it sounded for 0.76.

```calmsynth
setting room "north wall" brick
setting room "east wall" brick
setting room "south wall" brick
setting room "west wall" brick
setting room ceiling oak
```

The walls can be tuned, and that tempted a second idea here, but a tuned wall rings only when something hits it. With the north wall and the floor tuned and turned up 20 dB, the struck bars render the same to the sample: their sound in the air does not shake the walls. Tuned walls belong to things thrown at them.

## 4. Where you stand

In a room, the sound from the bar falls 6 dB each time the distance doubles, and the room's tail does not: it fills the room evenly, so it is as loud wherever the listener stands. Close to the bars the bar is louder; far from them the room is. Where the two are equal is the critical distance, which for a listener that hears every direction alike is 0.057 times the square root of the volume over the reverberation time, 0.39 metres here. The coincident pair favours what it faces, which pushes the balance point out, and measured, the bar and the room are equally loud at about 0.75 metres.

So the listener moves up to 1.8 metres from the south wall, 0.7 metres in front of the bars (0.8 in a straight line, the bars being lower than the ear), where the bar and the room are heard about equally: the bar's own sound is 0.7 dB under the room's. As the kit came, at 1.55 metres, the room was 6.4 dB over the bar, and at 2.2 metres it is 8.6 dB over, a wash with the stroke at its front. The bar's sound rises by 5.4 dB from 1.55 metres to 0.8 metres, where the inverse square law predicts 5.7, and the room's stays within 1.3 dB.

```calmsynth
set room "listener y" 1.8
```

The pair can also be turned. Facing south, away from the bars, the bar is heard 12.5 dB quieter and the room as it was, so the room is 12.6 dB over the bar without the listener moving at all. Far Hall Bars, in the family, uses that.

## 5. Level and macros

The kit's level input sets how loud everything the microphones hear is. The stroke's first moment stands about 15 dB over the phrase's short-term loudness, so the level is set by the true peak: 10.8 dB puts the phrase at -3.7 dBTP and -18.7 LUFS short-term, held down by its peak.

```calmsynth
set room level 10.8
```

The first macro, distance, walks the listener back 1.5 metres, from 0.7 metres to 2.2 metres from the bars. The bar's sound falls and the room's does not, so the macro is the patch's reverb amount, done the way a room does it: at its end the room is 8.6 dB over the bar, and the phrase is 3.1 LU quieter, its peak 5.9 dB lower.

The second macro, size, doubles every measure of the room, to 10 by 8 by 6 metres, and moves the bars and the listener with it so that they stay 0.7 metres apart near the middle. Sabine's volume over area grows with the length, so doubling every measure should double the reverberation time, and it does, from 1.3 to 2.6 seconds; four times the surface takes four times the sound, so the tail should be 6 dB quieter in all, and it is 5.3 dB quieter. A bigger room is a longer and quieter tail, and by its geometry its first echoes come further behind the stroke.

```calmsynth
insert macro free
rename "free macro1" distance
modulate distance value room "listener y" 0 -1.5
insert macro free
rename "free macro1" size
setting size macro 2
modulate size value room width 0 5
modulate size value room depth 0 4
modulate size value room height 0 3
modulate size value room "object 1 x" 0 2.5
modulate size value room "object 1 y" 0 2.5
modulate size value room "listener x" 0 2.5
modulate size value room "listener y" 0 2.5
save "patches/objects/Brick Room Bars CL.calmsynth"
```

## 6. The family

Each starts from Brick Room Bars and changes the room or where it is heard from; the bars and the mallet stay as they are.

### 6.1. Stairwell Bars

A stairwell is a shaft of concrete, narrow and tall: here 2.4 metres wide, 3 deep, and 10 high, the bars in the middle of its width and the listener still 0.7 metres from them. Its volume is 72 cubic metres in 122 square metres of concrete, which predicts 4.3 seconds at the 2.2 percent the concrete room measured; it rings for 4.6. The shaft's height is heard as an echo of its own: with the tail taken out to hear the echoes alone, the sound 50 milliseconds after the stroke is 19 dB louder in this shaft than in one 3 metres high, where the geometry puts the echo from its top. Listen for that late slap behind each stroke and a tail that holds the whole phrase. The size macro widens the shaft into a concrete hall.

```calmsynth
load "patches/objects/Brick Room Bars CL.calmsynth"
setting room "north wall" concrete
setting room "east wall" concrete
setting room "south wall" concrete
setting room "west wall" concrete
setting room ceiling concrete
setting room floor concrete
set room width 2.4
set room depth 3
set room height 10
set room "object 1 x" 1.2
set room "object 1 y" 2.6
set room "listener x" 1.2
set room "listener y" 1.9
set room level 9.2
save "patches/objects/Stairwell Bars CL.calmsynth"
```

### 6.2. Wood Studio Bars

Oak walls in place of the brick make a room of boards on every side, the light and stiff kind all round. From the 15 percent the oak absorbed in Brick Room Bars, worked back from its 1.3 seconds and the brick's 2.9 percent, Sabine predicts 0.68 seconds; it rings for 0.86, a quarter longer. The tail is short and bright, its centroid from 0.9 kHz at the stroke to 1.8 kHz half a second later, as the boards keep the treble and take the bass. Listen for a tight, airy room, shorter than the brick, the bars a little drier and brighter around their tails.

```calmsynth
load "patches/objects/Brick Room Bars CL.calmsynth"
setting room "north wall" oak
setting room "east wall" oak
setting room "south wall" oak
setting room "west wall" oak
set room level 10.8
save "patches/objects/Wood Studio Bars CL.calmsynth"
```

### 6.3. Far Hall Bars

The same brick and oak in a hall 12 metres wide, 20 deep and 8 high, the bars near the north end and the listener 12 metres from them. Sabine predicts 3.6 seconds and the hall rings for 4.0. The critical distance is now 1.2 metres for an ear that hears every way alike, so at 12 metres the bars are heard almost wholly by the hall: the stroke's front is softened, the notes blur into one another, and the level wants raising by 16 dB to stand with the others. Walking back 1.5 metres changes little this far away, so here the distance macro also turns the pair round to face the south wall, which takes most of what is left of the bars' own sound. Turned part way, one of the pair's microphones points straight at the bars and the peak rises by 1.6 dB, which the level leaves room for.

```calmsynth
load "patches/objects/Brick Room Bars CL.calmsynth"
set room width 12
set room depth 20
set room height 8
set room "object 1 x" 6
set room "object 1 y" 16
set room "listener x" 6
set room "listener y" 4
modulate distance value room "listener facing" 0 180
set room level 26.8
save "patches/objects/Far Hall Bars CL.calmsynth"
```

### 6.4. Open Air Bars

With the walls and the ceiling open, the oak floor is a deck in the open air and the only surface left: the bars, one echo off the deck, and nothing after. The echo adds 0.8 dB to the phrase at 0.8 metres, where the bars' own sound is far the louder, and 3.8 dB to a C4 heard from 1.55 metres, so it counts for more the further back the listener is. With nothing to make bigger, the size macro goes. Outdoors there is no room to stay loud as the listener walks back, so the bar's sound falls as the inverse square law has it: 8.9 dB from 0.8 to 2.2 metres predicted, and 7.8 measured at the peak, the deck's echo keeping a little. The distance macro lifts the level by 6 dB as it goes, through a modulation renamed "distance lift", so that walking back is heard as further away more than as quieter. A dry bar's stroke stands well over its short-term loudness, so the level is held down by its true peak more than any of the others.

```calmsynth
load "patches/objects/Brick Room Bars CL.calmsynth"
setting room "north wall" open
setting room "east wall" open
setting room "south wall" open
setting room "west wall" open
setting room ceiling open
remove size
modulate distance value room level 0 6
rename mod2 "distance lift"
set room level 10.8
save "patches/objects/Open Air Bars CL.calmsynth"
```
