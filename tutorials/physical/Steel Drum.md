# Steel Drum

A steel pan is the end of an oil drum, hammered into a shallow bowl and then into dozens of separate notes, each a dimple in the steel. What makes it sound in tune where a bare metal plate would not is the tuner's hammer: each note area is shaped until its lowest three modes sit at the note, its octave, and its twelfth, 1, 2, and 3 times the note, so the pan rings like a voice with three bright harmonics. The plate's other modes are still there, off the harmonics and quiet. Here a note is a resonator of the formula kind with those three modes and five weak ones scattered above, struck by a rubber-tipped stick.

## 1. A stick on a tuned note

The starting patch's oscillator, WT1, becomes a mallet, the stick, and a resonator goes after it, the pan. The formula kind places its modes where its ratio formula says: the first three at the whole multiples, and the rest at 1.07 times their number with a little of `rand`, a draw from -1 to 1 different for each mode, so they sit off the harmonics as an untuned plate's modes do. The level formula gives the three tuned modes their weight, the octave 3 dB and the twelfth 5 dB under the note, and the rest a sixth of that and less.

```calmsynth
new "Steel Drum.calmsynth"
replace WT1 mallet
rename mallet1 stick
set stick hardness 1500
set stick noise 0.03
insert resonator before "voice sum" audio
rename resonator1 pan
setting pan kind formula
setting pan modes 8
setting pan "ratio formula" "if(n <= 3, n, n * 1.07 + 0.3 * rand)"
setting pan "level formula" "if(n <= 3, 1 / sqrt(n), 0.15 / n)"
set pan decay 1.6
set pan "top decay" 0.4
```

With key tracking on, as a new resonator has it, the pan follows the keys. The hardness of 1500 Hz is a stick wrapped in rubber, two thirds of a millisecond on the steel, which drives the note and its octave and twelfth fully and the high scattered modes hardly at all; struck harder, a pan player's stick brings those in, which is the metallic edge of a loud note. The decay of 1.6 seconds and top decay of 0.4 are a tenor pan's: the note sings for a second and its upper modes are gone in a few tenths.

## 2. Level

A struck note's front is far louder than its ring. A soft clipper with no drive at all leaves the ring as it is but just rounds the loudest fronts, as the steel itself, pushed hard, gives a little; the stick's amplitude of 4 sets how far into it a note goes, and the voice sum's dB sets the loudness. A room after the voice sum.

```calmsynth
set stick amplitude 4
insert "soft clipper" before "voice sum" audio
rename distortion1 steel
set steel drive 0
set "voice sum" dB 8
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 1.2
set room mix 0.1
```

## 3. Macros

Stick hardens the stick by up to 3000 Hz, from rubber toward bare wood, bringing the scattered upper modes in. Ring lengthens the note's decay by up to 2.5 seconds and its top decay by up to a second. Room brings the room up, taking the voice sum down 2 dB so the two together stay as loud; that modulation is renamed so the family can change it.

```calmsynth
insert macro free
rename "free macro1" "stick hardness"
modulate "stick hardness" value stick hardness 0 3000
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value pan decay 0 2.5
modulate ring value pan "top decay" 0 1
modulate ring value "voice sum" dB 0 -2
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 3
modulate "room amount" value room mix 0 0.3
modulate "room amount" value room decay 0 1.5
modulate "room amount" value "voice sum" dB 0 -2
rename mod7 "room level"
save "patches/physical/Steel Drum CL.calmsynth"
```

## 4. The family

Each starts from Steel Drum and changes the pan or the stick.

### 4.1. Handpan

A handpan is two steel shells pressed together, its notes tuned like a pan's to the note, octave, and twelfth, but played with the fingers and ringing far longer. The hand is soft, at 500 Hz, with a little skin noise, and the note rings for 3.5 seconds.

```calmsynth
load "patches/physical/Steel Drum CL.calmsynth"
set stick hardness 500
set stick noise 0.06
set pan decay 3.5
set pan "top decay" 0.8
set "voice sum" dB 8.5
save "patches/physical/Handpan CL.calmsynth"
```

### 4.2. Steel Bass

The bass pans are whole drums, each with three or four big notes, and their notes are tuned only to the note and the octave. An octave down on the keys, the twelfth turned down with the scattered modes, and a longer ring.

```calmsynth
load "patches/physical/Steel Drum CL.calmsynth"
set pan pitch -12
setting pan "level formula" "if(n <= 2, 1 / n, 0.1 / n)"
set pan decay 2.5
set stick hardness 900
set "voice sum" dB 7.5
save "patches/physical/Steel Bass CL.calmsynth"
```

### 4.3. Muted Pan

A pan played with the palm resting on the note's edge: the ring stopped in a third of a second, so only the strike and the pitch are left, a dry steel pluck. With the ring gone the front is all there is, so the steel clipper is driven by 12 dB to round it and bring the pluck up to the others' loudness, and the room macro takes the dry pluck down further as the room comes up.

```calmsynth
load "patches/physical/Steel Drum CL.calmsynth"
set pan decay 0.35
set pan "top decay" 0.1
set stick noise 0.08
set steel drive 12
set "voice sum" dB 8
set "room level" maximum -4
save "patches/physical/Muted Pan CL.calmsynth"
```
