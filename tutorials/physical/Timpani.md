# Timpani

A timpano is a skin stretched over a copper bowl, tuned to a definite note. A plain round skin rings at 1, 1.59, 2.14, 2.30 times its lowest mode, which is no chord at all; what turns a kettledrum into a pitched instrument is the air: the air in the bowl and the air the skin pushes against load each mode differently, and in a good drum the modes that ring longest come out near 1, 1.5, 2, 2.44, and 2.9 times the principal. Those first three, a fifth and an octave over the principal, are why the timpani are heard as a note; the drum's very lowest mode, the skin moving as a whole, pushes so much air that it dies in a moment and is heard only as the thud of the stroke. Here the drum is a resonator of the formula kind with the modes Rossing measured, struck by a felt stick.

## 1. A felt stick on a tuned kettle

The starting patch's oscillator, WT1, becomes a mallet, the stick, and a resonator goes after it, the kettle. The felt blow and a hardness of 600 Hz are a general timpani stick. The dynamics of 24 dB is the timpani's great range from a whisper to a blow.

```calmsynth
new "Timpani.calmsynth"
replace WT1 mallet
rename mallet1 stick
setting stick blow felt
set stick hardness 600
set stick dynamics 24
set stick amplitude 8
insert resonator before "voice sum" audio
rename resonator1 kettle
setting kettle kind formula
setting kettle modes 12
setting kettle "ratio formula" "if(n == 1, 1, if(n == 2, 1.5, if(n == 3, 1.98, if(n == 4, 2.44, if(n == 5, 2.88, 0.45 * n + 0.66)))))"
setting kettle "level formula" "1 / n"
set kettle decay 3
set kettle "top decay" 0.6
```

The ratio formula gives the first five modes by name, with `if`, and continues past them in steps of 0.45, as the measured modes do. The level formula makes each fainter by its number, so the principal leads and the fifth and the octave stand 6 and 10 dB under it. The kettle follows the key: a 32-inch drum's lowest note is D2, a 23-inch drum's highest about C4. A stick's amplitude of 8 sets the level, as a felt blow rings low modes gently.

## 2. Level and a hall

A struck kettle's front is far louder than its ring. A soft clipper with no drive at all leaves the ring as it is and rounds only the loudest fronts, as a microphone preamp just touched does, and the voice sum's dB after it sets the loudness. Timpani are heard in a hall: a room after the voice sum, longer than the drums' rooms.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 preamp
set preamp drive 0
set "voice sum" dB 4
insert "classic reverb" before master audio
rename "classic reverb1" hall
set hall decay 1.8
set hall mix 0.12
```

## 3. Macros

Stick moves from felt toward wood: up to 2400 Hz harder, bringing up the upper modes and the attack. Ring lengthens the kettle's decay by up to 4 seconds. Hall brings the hall up.

```calmsynth
insert macro free
rename "free macro1" "stick hardness"
modulate "stick hardness" value stick hardness 0 2400
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value kettle decay 0 4
modulate ring value "voice sum" dB 0 -2
insert macro free
rename "free macro1" "hall amount"
setting "hall amount" macro 3
modulate "hall amount" value hall mix 0 0.3
modulate "hall amount" value hall decay 0 2
modulate "hall amount" value "voice sum" dB 0 -3
save "patches/physical/Timpani CL.calmsynth"
```

## 4. The family

Each starts from Timpani.

### 4.1. Timpani Roll

A roll is the stick striking again and again, faster than the drum can die. A mallet strikes again whenever a gate at its trigger opens, so a square LFO into the trigger rolls while the key is held: a square inserted free is a global LFO, here at 14 Hz, modulating the trigger from 0 to 1, so its gate opens fourteen times a second. Each stroke is at the note's velocity, and the kettle rings under all of them, building to far more than one stroke, so the stick's amplitude comes down to 1.5.

```calmsynth
load "patches/physical/Timpani CL.calmsynth"
insert square free
rename "free VA1" roll
set roll frequency 14
modulate roll audio stick trigger 0 1
set stick amplitude 1.5
set "voice sum" dB -6
save "patches/physical/Timpani Roll CL.calmsynth"
```

### 4.2. Timpani Glide

Pedal timpani retune while they ring, and the glissando of a struck drum swept by its pedal is their own sound. Mono with glide: a key played while another is held slides the ringing kettle to its note in 0.4 seconds, without striking it again. With one kettle sounding where the poly patch let notes overlap, the voice sum comes up 2.5 dB.

```calmsynth
load "patches/physical/Timpani CL.calmsynth"
mono glide
glide time 0.4
set "voice sum" dB 6.5
save "patches/physical/Timpani Glide CL.calmsynth"
```

### 4.3. Hard Timpani

Wooden sticks, for the dry, pointed strokes of a Baroque part: the felt blow at 2500 Hz, and a shorter ring.

```calmsynth
load "patches/physical/Timpani CL.calmsynth"
set stick hardness 2500
set kettle decay 2
set "voice sum" dB 4
save "patches/physical/Hard Timpani CL.calmsynth"
```
