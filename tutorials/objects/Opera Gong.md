# Opera Gong

A plate of the object-based kit, struck, rings as a plate does and nothing more: every blow the same sound, louder or softer. Real gongs, thunder sheets, and saws are not like that. Their metal is thin enough that a hard blow moves it a long way, and a sheet that moves a long way stretches, stiffens, and flexes, so the sound changes with how hard it is hit. The kit has inputs for each of these: glide, drive, wobble, and bend. This tutorial makes a gong whose pitch falls after a hard stroke, as the Chinese opera gong's does, and whose brightness swells just after the stroke, as a tam-tam's does. Its one idea is that these grow with the blow, faster than the blow does, so velocity plays them: a soft note is a plain ring, a hard one swoops and blooms. The family takes the same plate past any hand's force, into a thunder sheet, and, bent, into a musical saw and a flexatone.

## 1. A brass plate

Remove the starting oscillator, WT1, and put the kit before the voice sum's audio input. Its first object is already one for each key and tuned, so each key strikes its own object with its lowest mode at the key's pitch. Make it a brass plate with 24 modes. Loudness even sets every key's blow to a known loudness whatever its plate's size: measured on single notes, it brought them up about 20 dB from as it is, with C2 to C5 within 6 dB of each other. A microphone spacing of 0 puts the pair at one point, so nothing in the sound depends on stereo: the tail is still a little different left and right from the room's reflections, and sums to mono without loss.

```calmsynth
new "Opera Gong.calmsynth"
remove WT1
insert objects before "voice sum" audio
rename objects1 gong
setting gong "object 1 shape" plate
setting gong "object 1 material" brass
setting gong "object 1 modes" 24
setting gong "object 1 loudness" even
set gong "microphone spacing" 0
```

## 2. The beater

A gong is struck by a big, heavy, soft beater. Here it is a felt ball 6 centimetres across with 400 grams behind it, which at the same speed is louder and darker than the kit's light rubber ball. The mass is most of the gong's loudness: at the same speed, the 400 grams measured 17 dB louder on C3 than the ball's own weight. The ball's own sound is silenced; with the light ball, heard, it put 5 dB on the peak of every stroke, and behind 400 grams it measured as nothing, but silent it can never be the loudest thing in the room. The strike point is 0.45, a little off the middle, as a gong is struck beside its centre. Velocity sets the speed of the blow evenly in ratio, from 1 metre a second for the softest note to 6 for the hardest, so velocity 0.5 strikes at 2.4 and velocity 0.8 at 4.2.

```calmsynth
setting gong "launcher 1 striker material" felt
set gong "launcher 1 striker size" 6
set gong "launcher 1 striker mass" 400
setting gong "launcher 1 striker sound" silent
set gong "launcher 1 strike point" 0.45
set gong "launcher 1 slowest" 1
set gong "launcher 1 fastest" 6
```

A free plate's modes do not fall in a harmonic series. Struck so at C4, the loudest partials measured at 1, 1.92, 3.08, 3.46, 4.00, and 5.62 times the lowest: the near-octave at 1.92 gives a gong its hum, and the rest its clang. Brass rings long: the lowest mode of C3 took 42 seconds to fall 60 dB. As yet the plate is 2 centimetres thick, and that is the only reason it is not a gong.

## 3. Thin metal glides

When a thin sheet bends, its middle must stretch, the way a rope pulled sideways gets tighter. Stretched, it is stiffer, so it rings higher; as the ringing dies the movement shrinks, the stretch goes, and the pitch falls back. That is the gong's falling pitch, and it depends on how far the plate moves against how thick it is: the kit's glide is the rise, in semitones, at a movement as large as the thickness. The movement grows with the blow, and the stretch grows as the square of the movement, so a gong that is steady when tapped swoops when struck.

Thickness is the first control of this. With a glide of 0.8 and the blow of velocity 0.8, the preset's plate, 2 centimetres thick, measured no fall at all; at 5 millimetres the lowest partials fell 8 cents; at 2 millimetres, a real gong's thickness, they fell 1.6 to 1.8 semitones. A tuned plate keeps its pitch when it is made thinner.

```calmsynth
set gong "object 1 thickness" 0.2
set gong "object 1 glide" 0.8
```

Then velocity plays it. Measured on C3 before the drive of the next step, the lowest partial fell 0.15 semitones at velocity 0.3, 0.4 at 0.5, 1 at 0.7, 1.6 at 0.8, 3.3 at 0.9, and 4.4 at velocity 1, from blows of 1.7 to 6 metres a second: the blow grows 3.5 times and the fall 30 times. Listen for a soft note that simply rings and a hard one that starts sharp and sinks to its pitch over the first second or two, the opera gong's "wah". It turns silly where the fall passes about half an octave: the swoop is then the sound, not a colour of it, a slide whistle more than a gong. Glide never goes past an octave, however hard the blow.

## 4. Drive, the bloom

Thin metal does something else when it moves far: it stiffens unevenly, more on one swing than the next, and the energy of the low modes it was struck in spills upward into modes the soft beater never reached. A tam-tam's sound swells and brightens for a moment after the stroke because of it. The kit's drive is that spring: at 1, a movement as large as the thickness stiffens the plate as much again as its lowest mode's own spring. It is a spring and not a clipper, so it gives back what it takes and fades with the sound.

```calmsynth
set gong "object 1 drive" 2
```

Measured at velocity 0.8 by the centroid, the spectrum's centre of weight: without drive it starts at 715 Hz and only falls, to 456 Hz half a second later; with drive 2 it starts at 641 Hz and rises to 1 kHz at half a second before it falls. That rise is the bloom, and it is what to listen for: the sound gets brighter after the stroke instead of only darker. At velocity 0.5 it is a gentle lift, from 483 to 596 Hz, and a soft note barely blooms at all. Drive stiffens the plate at most about four and a half times, so it saturates: drive 4 measured nearly as drive 2 at velocity 0.8. It also makes the gong about 3 dB louder at that velocity, as the energy that went upward is heard more.

## 5. Level and room

The kit's audio comes from its shared half, so the kit's own level input sets the level. Gongs that overlap build up, and the phrase reads about -16 LUFS short-term with its true peak near -5 dBTP at a level of -6 dB. The two nonlinear inputs make the last fifth of velocity disproportionately loud: the phrase at velocity 1 measured 4 dB louder short-term than at 0.8 and reaches full scale, as a real gong struck flat out would. A small reverb follows, as the kit's studio room is nearly dead.

```calmsynth
set gong level -- -6
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 2.5
```

## 6. Macros

The first macro, swoop, adds 1.6 to the glide, so at its top the gong struck at velocity 0.8 measured falling 5.4 semitones rather than 1.2, the most extreme opera gong and just short of silly. A bigger glide is a louder gong, so the macro takes 3 dB from the level as it goes, through a modulation renamed "swoop trim". The second, space, opens the room, and as the tail adds to the loudness it takes 4 dB from the level too.

```calmsynth
insert macro free
rename "free macro1" swoop
modulate swoop value gong "object 1 glide" 0 1.6
rename mod1 "swoop glide"
modulate swoop value gong level 0 -3
rename mod1 "swoop trim"
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.3
modulate space value room decay 0 4
modulate space value gong level 0 -4
rename mod3 "space trim"
save "patches/objects/Opera Gong CL.calmsynth"
```

## 7. The family

Each starts from Opera Gong, or the flexatone from the musical saw, and changes a few things. None of them uses an object preset.

### 7.1. Giant Gong

Blows in the kit have no speed limit. At 40 metres a second for the hardest note, velocity 0.8 strikes at 19, four times anything an arm can do, and the plate moves so far that the drive is at its ceiling and the glide near its octave. A brass plate struck that hard dents out of tune for good, which would leave the patch worse after every note, so it is made never to break. What is left is a gong that roars and burns out. Measured on C2 at velocity 0.8, it starts brighter, its centroid at 1.24 kHz, and holds within 3 dB of its peak for half a second, where the Opera Gong has fallen 10 dB in a tenth of a second; and it dies sooner, 26 seconds to fall 60 dB against 34, and on C3 12.5 against 23, as the drive throws its energy into the upper modes, which die first. Listen for the swell and the shorter tail. The glide here is near its octave on every hard note, so the swoop macro measured little change in its upper half, and this is where the plate is silliest: a blow no arm could give, heard as one. It is much louder, so its level comes down 17.5 dB.

```calmsynth
load "patches/objects/Opera Gong CL.calmsynth"
set gong "launcher 1 fastest" 40
setting gong "object 1 breaks" never
set gong level -- -23.5
save "patches/objects/Giant Gong CL.calmsynth"
```

### 7.2. Thunder Sheet

A thunder sheet is a big, thin sheet of steel hung from one edge and shaken or struck, and its roar warbles because the whole sheet flexes back and forth slowly while it rings. The kit's wobble is that flex: how far a blow at 3 metres a second swings the pitch, harder blows further, and it dies with the sound. Wobble quickening makes it swing slowly when the swing is deep and quicken as it dies, as a big sheet does. Steel, a millimetre thick, with all 32 modes, struck near its edge at 0.15, where fewer modes have a still point. Without quickening, the pitch measured swinging 2.6 semitones at a steady 6 Hz at velocity 0.8; with it, at no steady rate. At a wobble of 6 the level swung 13.5 dB and the pitch could not be followed: a siren, not a sheet.

```calmsynth
load "patches/objects/Opera Gong CL.calmsynth"
setting gong "object 1 material" steel
setting gong "object 1 modes" 32
set gong "object 1 thickness" 0.1
set gong "object 1 wobble" 2
set gong "object 1 wobble rate" 6
set gong "object 1 wobble quickening" 4
set gong "launcher 1 strike point" 0.15
set gong level -- -8.8
save "patches/objects/Thunder Sheet CL.calmsynth"
```

### 7.3. Musical Saw

Bend a plate and every mode rises, but the upper ones are trapped in the curve and fade, so a bent sheet of steel sings nearly as a sine: the musical saw. The kit's bend is in semitones of that rise. Here the plate is steel, bent 5 semitones and tuned 5 down so that the keys stay in tune, and rubbed instead of struck, the kit's rubbing hand drawing a stick along it slowly, as a bow, so that it comes up over a second or two and sings while the key is held. Its glide and drive are taken out, as a bowed saw never moves far. The swoop macro now bends it instead: 7 semitones more at its top, so the pitch rises a fifth and the sound grows purer, its fourth partial measured falling from 10 to 33 dB under the first. That is how a saw is played, bending it further to go higher, and the macro is worth putting on the mod wheel. The trim takes 4 dB as it bends, as a purer sound is a louder one here. A DX7 LFO, the kit's one shared LFO, shakes the bend a quarter of a semitone either way at about 5 Hz, as the player's knee shakes the saw: measured as 39 cents of vibrato at 4.97 Hz.

```calmsynth
load "patches/objects/Opera Gong CL.calmsynth"
setting gong "object 1 material" steel
set gong "object 1 glide" 0
set gong "object 1 drive" 0
set gong "object 1 bend" 5
set gong "object 1 pitch" -- -5
setting gong "launcher 1 hand" rubs
set gong "launcher 1 slowest" 0.05
set gong "launcher 1 fastest" 0.3
disconnect "swoop glide"
modulate swoop value gong "object 1 bend" 0 7
rename mod3 "swoop bend"
depth "swoop trim" -- 0 -4
insert "dx7 lfo" before gong "object 1 bend" --name shake
rename mod3 vibrato
set shake wave 4
set shake speed 30
depth vibrato -- -0.25 0.25
set gong level 2.5
save "patches/objects/Musical Saw CL.calmsynth"
```

The plate's 2 millimetres matter here too: at 1 millimetre the rubbing caught a higher mode and the saw squealed at 1434 Hz for a C4. Rubbed, it held its note cleanly to a bend of 18, its partials only falling further; struck, as the next patch is, a 24-mode plate bent 12 measured its second mode 10 dB over its first, so the pitch leaps.

### 7.4. Flexatone

A flexatone is a small steel blade bent by the thumb, struck back and forth by two wooden balls on springs as it is shaken. From the saw, the rubbing hand becomes a rolling one, striking 12 times a second while the key is held, with a light rubber ball 1.5 centimetres across. The blade is bent 7 semitones and tuned 7 down, and given only three modes, as its curve traps nearly everything above them: with all 24, the struck blade's upper modes measured as loud as its note and its pitch read an octave low, and with three it read at C5, its second mode about as loud as the first. At the top of swoop, bent 12, the second and third measured 23 and 33 dB under the first, nearly a sine. The swoop macro bends it 5 more, the flexatone's thumb.

```calmsynth
load "patches/objects/Musical Saw CL.calmsynth"
setting gong "launcher 1 hand" rolls
set gong "launcher 1 hand rate" 12
setting gong "launcher 1 striker material" rubber
set gong "launcher 1 striker size" 1.5
set gong "launcher 1 striker mass" 0
set gong "launcher 1 slowest" 0.5
set gong "launcher 1 fastest" 3
set gong "object 1 bend" 7
set gong "object 1 pitch" -- -7
setting gong "object 1 modes" 3
depth "swoop bend" 0 5
set gong level 8
save "patches/objects/Flexatone CL.calmsynth"
```
