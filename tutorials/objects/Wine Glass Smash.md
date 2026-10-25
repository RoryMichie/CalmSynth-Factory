# Wine Glass Smash

The object-based kit has no limit on how hard a note strikes: a key's velocity becomes a speed in metres a second, and past what an object can take it fails the way its material does. Glass shatters into pieces that fly and clatter, steel dents out of tune, wood cracks and goes dead. This tutorial builds a row of wine glasses, one for each key, struck by a steel spoon, so that a light touch pings a glass, a firm one chips it, and a hard one smashes it across a concrete floor. It has two ideas. The first is reading the launcher's speeds as a velocity curve, so that you know which velocity breaks what before you play it. The second is the repair input, which mends what is broken and which a playable patch needs wired to something, or the first smash silences that key for good.

## 1. The glasses

Remove the starting oscillator, put the kit before the voice sum, and call it room. A new kit is a studio, an oak floor under acoustic panels; the floor here is concrete, which is what the pieces land on, hard and bright. The microphones are coincident, two directional capsules at one point, so the mono sum loses nothing to the delay between two spaced microphones. The debris spreads a little left and right for a listener with two ears; heard in one, nothing is missing.

The object is one for each key, as a new kit has it, tuned, so each key has a glass whose lowest mode is that key's pitch. A bowl is half a shell, open at its rim, which is what the cup of a wine glass is; glass, with a wall 2 millimetres thick.

```calmsynth
new "Wine Glass Smash.calmsynth"
remove WT1
insert objects before "voice sum" audio
rename objects1 room
setting room floor concrete
setting room microphones coincident
setting room "object 1 shape" bowl
setting room "object 1 material" glass
set room "object 1 thickness" 0.2
set room "object 1 mode 1 level" 2
```

The glass at middle C measured modes at 261.6, 740, 1419, 2295, and 3366 Hz, ratios of 1, 2.83, 5.42, 8.77, and 12.9. That is the series of a bell, and of a real wine glass, whose second mode sits between 2.3 and 2.9 times its first: the rim bending into four lobes, six, eight, and so on. Struck, the second mode came out 4 to 8 dB louder than the first wherever the striker hit, so the glass was heard at F sharp 5 rather than C 4. The mode 1 level of 2 lifts the lowest mode by 6 dB, as the ear expects of a glass tapped at the rim, and the keyboard plays in tune.

## 2. Velocity is speed

The launcher strikes with a ball of the striker material. A steel ball 1.5 centimetres across is a teaspoon's bowl, near the rim at a strike point of 0.9. Its slowest is the speed of the softest note and its fastest of the hardest, and between them the speed goes evenly in ratio, not in metres a second: the speed is the slowest times the fastest over the slowest raised to the velocity. With 0.3 and 8 metres a second, that ratio is 26.7.

```calmsynth
setting room "launcher 1 striker material" steel
set room "launcher 1 striker size" 1.5
set room "launcher 1 strike point" 0.9
set room "launcher 1 slowest" 0.3
set room "launcher 1 fastest" 8
```

Glass's own strength is 3 metres a second, and the kit's glass shatters: between its strength and twice its strength pieces break off it, and past twice its strength the whole glass goes to pieces. So the glass should first lose a piece where 0.3 times 26.7 to the velocity reaches 3, at a velocity of ln 10 over ln 26.7, 0.70, which is MIDI velocity 89; and it should go entirely at 6 metres a second, a velocity of ln 20 over ln 26.7, 0.91, MIDI 116. The kit's damage output says how broken an object is, from 0 to 1, and tapped at each velocity it read: at 0.65, a blow at 2.58 metres a second and no damage; at 0.7, 3.05 metres a second and damage 0.125, one of the glass's eight modes broken off; at 0.9, 5.87 metres a second, just short of twice the strength, damage 0.25; at 0.95, 6.92 metres a second and damage 1. The predictions hold to within the 0.05 steps measured.

So the bottom two thirds of the keyboard's travel pings the glass, the next fifth chips it, and the top tenth smashes it. A single note at C 4 measured -40 LUFS short-term at velocity 0.3 and -22 at velocity 1, an 18 dB span from a tap to a smash. Listen for the chip at velocity 0.8: the glass still rings, a little brighter (its spectral centroid went from 0.5 kHz to 1.2 kHz), with a few pieces ticking on the floor under it. Its slowest and fastest are where to start for any object: put its strength, and twice its strength, at the velocities you want them.

## 3. Pieces you can hear

A piece that breaks off rings at a pitch of its own, set by its size, and a smaller piece rings higher. The shards input says how many pieces each lost mode becomes, from 1 to 8; at 4 a shattering is four times as full, and smashed at velocity 1 it measured 7 dB louder than at 1. Each piece takes a place among the most objects, and a glass in pieces makes up to 32 of them, so most objects goes to 64 to leave room for the next smash before the last has settled.

The glasses stand on the floor, at a height of 5 centimetres. Left where a new kit puts them, 80 centimetres up as on a table, a smash measured a spike and then 0.15 seconds of near silence, 67 dB down, before the clatter: the pieces ring when they land, not while they fall, so a glass smashed at table height is a crack, a gap, and a crash. On the floor the clatter follows the blow at once.

```calmsynth
set room "object 1 shards" 4
setting room "most objects" 64
set room "object 1 z" 0.05
```

Watch where the pieces ring. A wine glass's are big enough: the smash at velocity 1 measured a spectral centroid between 4.9 and 8.2 kHz over its first two seconds, with its loudest third octaves at 2, 6.3, and 8 kHz. A jam jar 8 centimetres across, thrown at the same floor, is another matter: its shards measured a centroid of 11 to 11.6 kHz, near the top of what most adults hear and above what many do, a thin whine where a crash should be. Twice as wide, at 16 centimetres, its pieces measured 5.4 kHz. If a smash comes out quieter and thinner than you expect, make the object, and so its pieces, bigger.

## 4. Mending

A glass for each key stays broken. Struck again after a smash, a key measured almost nothing, peaks 24 dB under the first blow: the spoon tapping what is left. The repair input mends every object each time it rises past 0.5, so the patch needs something that rises at every note.

The note's gate is the obvious thing, and it is wrong for a keyboard. The kit plays for all voices, so it hears one gate for the lot, and while any key is held that gate is already up: tried here with a key held under a smash, the smashed glass stayed broken until 0.4 seconds later, when the held voice's gate came round again. An envelope that rises and falls in 10 milliseconds at the start of every note gives a fresh rise at each one, whatever else is held.

```calmsynth
insert envelope free --name mend
set mend attack 0.001
set mend decay 0.01
set mend sustain 0
set mend release 0.01
modulate mend level room repair 0 1
```

The pulse reaches 0.5 two to four milliseconds after the blow, so each note smashes a whole glass and then sets out a fresh one for the next. Mending does not call back what has already flown: a smash followed by a quiet note on another key, mending at that note, measured exactly as the smash alone, every piece landing and ringing as before. Only what the next blow meets is new.

## 5. Level and macros

The phrase at velocity 0.8, seven notes in three and a half seconds, chips every glass, and measured -17.5 LUFS short-term with its true peak at -5.9 dBTP, so the kit's level stays at 0 dB. The steel spoon's contact on glass is a spike far above the ringing, 20 dB on a single note, so level is set by the true peak.

The first macro, force, raises the fastest from 8 to 20 metres a second, so the same touch hits harder; each modulation is named as it is made, and as a new one takes the lowest free number, each is mod2 in turn. At the top the first piece breaks off at velocity 0.55 and the whole glass goes at 0.71, so half the keyboard still pings and the upper half smashes. Chips are the loudest thing these glasses do, louder than a smash, since a chipped glass rings on and adds its pieces; the force trim takes 4.5 dB from the level across the macro's travel, which kept the phrase's true peak at or under -3.3 dBTP at every one of 33 steps. The second macro, space, raises the room's tail by 12 dB, a concrete room's long bright ring, and takes 3 dB from the level to keep the sum where it was.

```calmsynth
insert macro free
rename "free macro1" force
modulate force value room "launcher 1 fastest" 0 12
rename mod2 "force speed"
modulate force value room level 0 -4.5
rename mod2 "force trim"
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room reverb 0 12
rename mod2 "space tail"
modulate space value room level 0 -3
rename mod2 "space trim"
save "patches/objects/Wine Glass Smash CL.calmsynth"
```

## 6. The family

Each fails as its own material does.

### 6.1. Dented Steel Bowls

Steel dents: each blow past its strength puts its modes out of tune for good, and a further blow puts them further out. Steel's own strength is 12 metres a second, beyond these speeds, so it comes down to 1.5, a thin bowl of 1 millimetre, and every note above velocity 0.5 dents its bowl. A hard plastic mallet replaces the spoon, the bowls ring for 3 seconds, and the lowest mode goes back to its own level, as steel's ring is its upper modes.

A bowl that dents further each hit must not be mended at each note, so the mend envelope is held shut except on the keys below C 2, which no longer strike anything: a function of the key gives 1 below MIDI key 36 and 0 above, and it multiplies the envelope's gate. Any key in the bottom octave and a half sets out new bowls. Struck again and again at velocity 0.8, middle C's bowl measured C 4 minus 41 cents on its first blow, which dents it as it rings, B 3 plus 39 on the second, B 3 plus 45 on the fifth, and C 4 minus 36 on the ninth: each dent moves it by tens of cents, either way, and it never comes back to C on its own. Listen for the phrase going sour as it repeats, and for a bottom key bringing it back.

```calmsynth
load "patches/objects/Wine Glass Smash CL.calmsynth"
setting room "object 1 material" steel
set room "object 1 thickness" 0.1
set room "object 1 strength" 1.5
set room "object 1 decay" 3
set room "object 1 mode 1 level" 1
setting room "launcher 1 striker material" plastic
set room "launcher 1 striker size" 2.5
setting room "launcher 1 lowest key" C2
insert function free --name "low keys"
modulate note key "low keys" x 0 1
setting "low keys" formula "if(x < 0.28, 1, 0)"
modulate "low keys" out mend gate 0 1
set room level 10.9
set "force trim" maximum -- -8
set "space trim" maximum -- -5
save "patches/objects/Dented Steel Bowls CL.calmsynth"
```

Steel does not lose loudness as it fails the way glass does, so force raises the true peak more, and its trim is 8 dB.

### 6.2. Cracking Crate

Wood cracks: past its strength it goes deader, and now and then sheds a piece. From the steel bowls, keeping their bottom-key mend, the object becomes a box, a crate whose oak panels are 12 millimetres thick, its strength 2.5 metres a second, and a 500 gram steel hammer head strikes it. The rattle input catches random modes short a moment after a blow past the object's strength, as a split board buzzes against its neighbour.

```calmsynth
load "patches/objects/Dented Steel Bowls CL.calmsynth"
setting room "object 1 shape" box
setting room "object 1 material" oak
set room "object 1 thickness" 1.2
set room "object 1 strength" 2.5
set room "object 1 decay" 0
set room "object 1 rattle" 0.5
setting room "launcher 1 striker material" steel
set room "launcher 1 striker size" 3
set room "launcher 1 striker mass" 500
set room "object 1 shards" 1
set "force speed" maximum 6
set "force trim" maximum -- -3.5
set room level -- -10.5
save "patches/objects/Cracking Crate CL.calmsynth"
```

The pieces a crack sheds are few and heavy, and with the glass's four shards to each they landed as spikes up to 4 dB over the hammer's own, at random as force moved; one shard each keeps them in proportion. Force reaches 14 metres a second here rather than 20, as at 20 the hammer's spike rose faster across the macro than any straight trim could follow.

Six blows on one crate at velocity 0.8 measured its damage at 0.22, 0.38, 0.51, 0.61, 0.69, and 0.75, and the ring after each blow shorter: the first fell 53 dB in half a second, the fourth 92 dB in 0.3 seconds, and from the fifth on the crate is silent 0.3 seconds after the hammer. Listen for each blow on the same key going duller and shorter until the crate only thuds, and for a bottom key making it ring again. A hammer on oak is a spike 21 dB over the phrase, so this one is quieter than its siblings, its level set by its true peak.

### 6.3. Glass Jar Smash

A thrown object is new at every note. With the object launched only and the launcher throwing it, each note makes a fresh jar and throws it at the concrete, so nothing carries over from note to note and the mend pulse has nothing to do. This is the glass jar preset at 16 centimetres across, for the reason in section 3. A preset is kept as a setting and laid over the object again each time the patch loads, so its shape, material, and modes cannot be changed while it is chosen; its size and thickness are inputs, and those survive.

The throw starts short of what it hits, at a distance of 0, so it lands at once at the speed the velocity gives, and it goes down and forward at 30 degrees. Thrown straight down, each jar landed where the last lay, and the second rang its lowest mode at nearly full scale, without decaying, for about a second; thrown at a slant, the last jar has skidded away before the next arrives. A slanting jar meets the floor at less than its full speed: at velocity 0.8 the blow measured 3.66 metres a second, enough to chip it, and at velocity 1, 7.06, a smash whose pieces measured a centroid of 6.1 kHz.

```calmsynth
load "patches/objects/Wine Glass Smash CL.calmsynth"
setting room "object 1" "launched only"
setting room "object 1 preset" "glass jar"
set room "object 1 size" 16
set room "object 1 mode 1 level" 1
setting room "launcher 1" throw
setting room "launcher 1 throw starts" "short of what it hits"
set room "launcher 1 elevation" -- -30
set "force trim" maximum -- -8
set "space trim" maximum -- -6
set room level -- -8.5
save "patches/objects/Glass Jar Smash CL.calmsynth"
```

A thrown jar keeps ringing louder as force rises, so its trims are 8 and 6 dB. A jar can hold something: an object inside an object, as beads in a shaker, and the setting when shattered says what becomes of them when it breaks, let go to spill across the floor or held on in a shell no one hears. Eight glass marbles in this jar, let go and held on, measured 6.2 dB apart on a single smash. They are left out all the same. In a phrase, marbles, shaker beads, and ball bearings inside a breaking jar each set off, at some force settings, a ring at full scale 30 dB over everything else, and grains, as rice or sand, in a container that breaks stop the kit outright: the command line panics in its modal code.

### 6.4. Pane Against Brick

From the jar, the jar becomes a plate of glass 30 centimetres across and 4 millimetres thick, thrown level from 1.2 metres up at a brick north wall. A wide, thin pane bends under a blow and breaks at far less than a small, thick jar, so its strength comes down to 1 metre a second. Soft throws bump the wall, slide down it, and shatter on the concrete below; hard ones shatter at the wall and rain down.

```calmsynth
load "patches/objects/Glass Jar Smash CL.calmsynth"
setting room "object 1 preset" none
setting room "object 1 shape" plate
set room "object 1 size" 30
set room "object 1 thickness" 0.4
set room "object 1 strength" 1
setting room "north wall" brick
set room "launcher 1 elevation" 0
set room "launcher 1 z" 1.2
set "force speed" maximum 4
set "force trim" maximum -- -5
set "space trim" maximum -- -4
set room level -- -14.3
save "patches/objects/Pane Against Brick CL.calmsynth"
```

At glass's own strength of 3 the pane only chipped at the wall at velocity 0.6, fell, and lay ringing at nearly full scale; at 1 every throw goes to pieces. Force reaches only 12 metres a second here, as the pane's true peak rose 10 dB across the full 20, faster than a straight trim follows; at 12 it rose 5 dB, which the force trim of 5 dB takes back. Listen for the wall's knock before the glass at soft velocities, and for the rain of pieces at hard ones.
