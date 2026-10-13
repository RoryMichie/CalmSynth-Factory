# Woodblock

A woodblock is a block of hard wood hollowed by a slit, struck with a stick: a short, dry "tok" with a clear pitch. Claves, temple blocks, and slit drums are its relatives: each is a piece of wood ringing in a handful of modes for a fraction of a second. A bar free at both ends rings at 1, 2.76, 5.40, and 8.93 times its lowest mode; a block of wood does much the same, and its high modes die fast in the wood. Here it is a resonator of the bar kind with six modes, struck by a hard mallet.

## 1. A stick on a bar

The starting patch's oscillator, WT1, becomes a mallet, the stick, and a resonator goes after it, the block. With key tracking off it is at 900 Hz on every key. The stick strikes a quarter of the way along and the block is heard near its end, where every mode moves, so both the lowest and the 2.76 sound; the level formula of 1 over n squared turns each higher mode down so the lowest leads. The decay of a quarter of a second and the top decay of 0.08 make the block dry: its 2.76 mode is gone in a seventh of a second and its 5.40 in a sixteenth.

```calmsynth
new "Woodblock.calmsynth"
replace WT1 mallet
rename mallet1 stick
set stick hardness 5000
set stick noise 0.05
set stick amplitude 20
insert resonator before "voice sum" audio
rename resonator1 block
setting block kind bar
setting block modes 6
setting block "key tracking" off
set block frequency 900
set block decay 0.25
set block "top decay" 0.08
set block "strike point" 0.25
set block "pickup point" 0.05
setting block "level formula" "1 / n ^ 2"
```

A mallet's blow rings what it strikes by the blow's area, which at a hardness of 5000 Hz is small, and a bar's few modes at 900 Hz and up take little of it, so the stick's amplitude is 20: 26 dB louder than a blow of 1. The hardness of 5000 Hz is wood on wood, a fifth of a millisecond; a twentieth of the blow is noise, the click of the contact.

## 2. Drive and a room

A soft clipper driven by 18 dB rounds the very front of each stroke, so the block can stand as loud as the others without its first peak clipping. A woodblock is one block, so the patch is mono with retriggering. A room after the voice sum.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 drive
set drive drive 18
set "voice sum" dB 5
mono retrigger
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 0.8
set room mix 0.08
```

## 3. Macros

Ring lengthens the block's decay by up to half a second, from a dry tok toward a ringing bar. Room brings the room up.

```calmsynth
insert macro free
rename "free macro1" ring
modulate ring value block decay 0 0.5
modulate ring value block "top decay" 0 0.15
modulate ring value "voice sum" dB 0 -3
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 2
modulate "room amount" value room mix 0 0.3
modulate "room amount" value room decay 0 1
modulate "room amount" value "voice sum" dB 0 -2
save "patches/drum/Woodblock CL.calmsynth"
```

## 4. The family

Each starts from Woodblock and changes the wood.

### 4.1. Claves

Claves are two round sticks of rosewood, one held loosely in a cupped hand and struck by the other, high, bright, and ringing. They are held where the lowest mode does not move, so it rings freely: struck and heard in the middle, where only the lowest and the 5.40 mode move, the 2.76 is silent and the clave is nearly a pure tone at 2500 Hz.

```calmsynth
load "patches/drum/Woodblock CL.calmsynth"
set block frequency 2500
set block decay 0.35
set block "strike point" 0.5
set block "pickup point" 0.5
set "voice sum" dB -3
save "patches/drum/Claves CL.calmsynth"
```

### 4.2. Temple Block

A temple block is a round, hollow block, struck with a softer mallet: lower, at 500 Hz, rounder, and ringing a little longer.

```calmsynth
load "patches/drum/Woodblock CL.calmsynth"
set block frequency 500
set block decay 0.35
set stick hardness 2000
set "voice sum" dB 4
save "patches/drum/Temple Block CL.calmsynth"
```

### 4.3. Log Drum

A slit drum's tongues are cut into the log and held at one end, as a tine is, so their modes are at 1, 6.27, and 17.55: a deep, round note with almost nothing above it. A tine's places run from its held end, 0, to its free tip, 1, and the held end barely moves, so the tongue is struck and heard near its tip. A soft rubber mallet at 800 Hz and a long ring.

```calmsynth
load "patches/drum/Woodblock CL.calmsynth"
setting block kind tine
set block frequency 220
set block decay 0.7
set block "top decay" 0.2
set stick hardness 800
set stick noise 0
set block "strike point" 0.9
set block "pickup point" 0.95
set "voice sum" dB -3
save "patches/drum/Log Drum CL.calmsynth"
```

### 4.4. Jam Block

A plastic block, as drummers mount on a kit: higher, harder, and drier still.

```calmsynth
load "patches/drum/Woodblock CL.calmsynth"
set block frequency 1200
set block decay 0.12
set stick hardness 8000
set stick noise 0.1
set "voice sum" dB 7
save "patches/drum/Jam Block CL.calmsynth"
```
