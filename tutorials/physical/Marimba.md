# Marimba

The instrument kit's marimba preset is a round mallet striking a bar of 24 modes, with a tube under each note that blooms at the note's own pitch after the stroke, as the resonator pipes hung under a marimba's bars do. This tutorial plays the kit as it comes, with the mallet a little harder, the tubes louder, a level, and a room, and puts the mallet's softness on a macro. Its one idea is the tube: a bar alone is a short, glassy knock, and the tube is what gives a marimba its round, singing body.

## 1. The kit

Remove the starting oscillator, WT1, and put the marimba before the voice sum's audio input. It is the instrument kit with its marimba preset: a round hammer, which is the mallet module's smooth hump, on a bar free at both ends, struck near its middle at 0.45 and heard at 0.3, with no dampers, so every note rings until it dies.

```calmsynth
new "Marimba.calmsynth"
remove WT1
insert marimba before "voice sum" audio
rename "instrument kit1" marimba
```

The bar is a plain bar: its modes are at 1, 2.76, and 5.40 times the note, the roots of a free bar's equation, which is the overtone series of a glockenspiel's steel bar. A marimba maker carves the underside of each wooden bar to pull its second mode down to four times the note; the kit does not, so its marimba is the brighter, glassier cousin. Tuned Marimba, beside this one, builds the carved bar from parts. The decays fall from 1.5 seconds in the bass to 0.3 in the treble, and the top decays faster still, so the high partials of every note die first, as wood's do.

## 2. A harder mallet and louder tubes

The preset's mallet is 600 Hz at the bottom and 3000 Hz at the top. At 1000 and 4000 the stroke has more of its upper modes, a rubber mallet rather than yarn, and the macro below can soften it again. The tube is a single mode at the note's pitch, rung by the bar; at 0 dB it comes to the bar's level once it has rung up. At 6 dB it is the louder of the two after the stroke, which fills the space between notes and takes some of the edge off the attack.

```calmsynth
set marimba "bass hardness" 1000
set marimba "treble hardness" 4000
set marimba "tube level" 6
```

## 3. Level and room

The kit's audio comes from its shared half, so the voice sum's dB does not touch it: a gain after the voice sum sets the level. A struck bar's attack stands about 15 dB over what follows, so the level is set by the true peak, and the phrase reads about -19 LUFS short-term with the peak near -4 dBTP. A small room follows.

```calmsynth
insert gain before master audio
rename gain1 level
set level dB 10.6
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 1.6
set room "pre-delay" 0.012
```

## 4. Macros

The first macro, yarn, softens the mallet: it takes 750 Hz from the bass hardness and 2800 Hz from the treble, leaving 250 and 1200, which is a soft yarn mallet that rings the bar's fundamental and little else. A softer stroke is a quieter one at the same velocity, so the macro lifts the level by 3 dB as it goes, through a modulation renamed "yarn lift". The second macro, space, opens the room.

```calmsynth
insert macro free
rename "free macro1" yarn
modulate yarn value marimba "bass hardness" 0 -750
modulate yarn value marimba "treble hardness" 0 -2800
modulate yarn value level dB 0 3
rename mod3 "yarn lift"
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.3
modulate space value room decay 0 2.5
save "patches/physical/Marimba CL.calmsynth"
```

## 5. The family

Each starts from Marimba and changes a few things.

### 5.1. Glockenspiel

The free bar's overtones are a glockenspiel's, so the kit's bar becomes one by being steel instead of wood: two octaves up, struck by a hard brass mallet, ringing far longer (6 seconds in the bass, 2 in the treble), its upper modes ringing too, and with no tubes, which a glockenspiel does not have. The yarn macro still softens it, towards a rubber mallet.

```calmsynth
load "patches/physical/Marimba CL.calmsynth"
set marimba pitch 24
set marimba "bass hardness" 4000
set marimba "treble hardness" 12000
set marimba "bass decay" 6
set marimba "treble decay" 2
set marimba "bass top decay" 3
set marimba "treble top decay" 1
setting marimba tubes off
set level dB 9
save "patches/physical/Glockenspiel CL.calmsynth"
```

### 5.2. Steel Plates

Any exciter strikes any part. A plate's modes are every pair of whole numbers m and n, m squared plus n squared over the aspect squared, so they are dense and do not fall into a series: struck harder, at 2500 Hz in the bass and 8000 in the treble, and left ringing 5 seconds, it is a set of tuned steel plates, its pitch less certain than the bar's and its tail a wash of close modes. Softened, the plates lose less of their level than the wooden bar does, so the yarn macro lifts them by 1 dB rather than 3.

```calmsynth
load "patches/physical/Marimba CL.calmsynth"
setting marimba part plate
setting marimba tubes off
set marimba "bass hardness" 2500
set marimba "treble hardness" 8000
set marimba "bass decay" 5
set marimba "treble decay" 1.5
set marimba "bass top decay" 2
set marimba "treble top decay" 0.6
set "yarn lift" maximum 1
save "patches/physical/Steel Plates CL.calmsynth"
```

### 5.3. Marimba Bounce

The kit's hammer can bounce as the mallet module's does: with a bounce time of 0.08 seconds and a bounciness of 0.55, each stroke is followed by a few quicker, softer, duller ones, a mallet let fall loosely on the bar instead of lifted away, sooner for a softer note as from a lower drop.

```calmsynth
load "patches/physical/Marimba CL.calmsynth"
set marimba "bounce time" 0.08
set marimba bounciness 0.55
save "patches/physical/Marimba Bounce CL.calmsynth"
```
