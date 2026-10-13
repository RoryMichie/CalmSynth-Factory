# Acoustic Kick

A bass drum is a wide, loose skin struck by a felt beater on a pedal. Three things make it sound like one: the skin's low note, a little under 60 Hz, dying within half a second; the beater's click, a short burst high above the note; and the pitch drop, as the skin is stretched tighter by a hard blow and its note starts high and falls back within a few hundredths of a second. Here the skin is a resonator of the membrane kind, the beater a mallet with a felt blow, and the pitch drop an envelope on the skin's frequency, as deep as the note is hard.

## 1. A beater on a skin

The starting patch's oscillator, WT1, becomes a mallet, the beater, and a resonator goes after it, the skin. The felt blow is the pulse a felt head makes, rising steeply as the felt is squashed, which keeps more above its hardness than the round blow does. A hardness of 3000 Hz is a firm felt beater: in touch with the skin for a third of a millisecond.

```calmsynth
new "Acoustic Kick.calmsynth"
replace WT1 mallet
rename mallet1 beater
setting beater blow felt
set beater hardness 3000
set beater noise 0.05
insert resonator before "voice sum" audio
rename resonator1 head
setting head kind membrane
setting head modes 64
setting head "key tracking" off
set head frequency 55
set head decay 0.45
set head "top decay" 0.04
set head "strike point" 0.15
set head "pickup point" 0.2
setting head "level formula" "1 / n"
```

With key tracking off the skin is at 55 Hz on every key. The decay of 0.45 seconds is the lowest mode's fall of 60 dB; the top decay of 0.04 makes everything higher die almost at once, as the felt muffling inside a kick drum does, so the note is a round boom with no ring above it. The beater lands a little off centre, at 0.15 of the way to the rim: enough to sound the modes beside the lowest, as a real beater does, and the level formula turns each mode down by its number so the lowest stays on top.

## 2. The pitch drop

An envelope in one-shot mode, with no attack and no sustain, falls from 1 to nothing in its decay whatever the key does. Modulated onto the skin's frequency it raises the note at the moment of the blow and lets it fall back to 55 Hz. The exponential decay of 0.12 seconds puts most of the fall in the first few hundredths, as a skin's does.

How far the note is raised is the modulation's maximum. Resting at 0, with the note's velocity modulated into it from 0 to 25 Hz, a soft note barely bends and a hard one starts 25 Hz up, which is the physics: a harder blow stretches the skin further.

```calmsynth
insert envelope free
rename "free env1" tension
setting tension mode one-shot
set tension attack 0
set tension sustain 0
setting tension "decay shape" exponential
set tension decay 0.12
modulate tension level head frequency 0 25
rename mod1 "tension depth"
set "tension depth" maximum 0
modulate note velocity "tension depth" maximum 0 25
```

## 3. Drive

A soft clipper after the skin squashes the front of each blow and fattens its body, as a kick drum pushed into a preamp is, and as no clipper's output can pass full scale, the voice sum's dB after it sets both the loudness and the highest peak of the skin. A kick is one drum, so the patch is mono with retriggering: a new blow lands on a skin still ringing from the last, as on the real drum, rather than on a second skin beside it, and two blows close together never add up past the clipper's ceiling.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 drive
set drive drive 24
set "voice sum" dB 7.5
mono retrigger
```

## 4. The click and a room

The beater's click is heard straight from the beater, not through the skin. A band pass beside the skin, fed from the beater too, keeps a narrow band round 3.5 kHz of the blow, and a gain before it sets how loud the click is. With a Q of 8 the band pass rings for a few milliseconds, so the click is a short tick with some body rather than a single spike, and it goes through the clipper with the skin, which rounds it as it rounds the skin's front. A room after the voice sum, its low cut keeping the boom out of it, puts the drum in a space.

```calmsynth
insert "band pass" beside head
rename filter1 click
connect beater audio click audio
insert gain before click audio
rename gain1 "click level"
set "click level" dB -4
set click cutoff 3500
set click Q 8
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 0.6
set room mix 0.06
```

## 5. Macros

Punch adds to the tension depth's maximum, up to 30 Hz more of pitch drop, and slows the drop by up to 0.15 seconds, so it is heard as a pitch and not only as a thump. Ring lengthens the skin's decay by up to 0.8 seconds, toward an open, unmuffled drum, and takes the voice sum down as the longer notes add up. Click brings the beater's click up by 6 dB. Room brings the room up.

```calmsynth
insert macro free
rename "free macro1" punch
modulate punch value "tension depth" maximum 0 30
modulate punch value tension decay 0 0.15
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value head decay 0 0.8
modulate ring value "voice sum" dB 0 -4
insert macro free
rename "free macro1" "click amount"
setting "click amount" macro 3
modulate "click amount" value "click level" dB 0 6
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 4
modulate "room amount" value room mix 0 0.3
modulate "room amount" value room decay 0 1
modulate "room amount" value "voice sum" dB 0 -2
save "patches/drum/Acoustic Kick CL.calmsynth"
```

## 6. The family

Each starts from Acoustic Kick and changes the drum or the beater.

### 6.1. Jazz Kick

A bop drummer's 18-inch bass drum, tuned high and left open: 80 Hz, ringing for most of a second, a softer beater, and a quicker pitch drop, as a tighter skin springs back sooner.

```calmsynth
load "patches/drum/Acoustic Kick CL.calmsynth"
set head frequency 80
set head decay 0.9
set head "top decay" 0.12
set beater hardness 1500
set tension decay 0.06
set "voice sum" dB 3
save "patches/drum/Jazz Kick CL.calmsynth"
```

### 6.2. Dead Kick

A kick with a pillow against the skin: it stops in a sixth of a second. The clipper is driven 10 dB harder, so the short note is squashed into a fat thump and stands as loud as the others. The seventies studio kick.

```calmsynth
load "patches/drum/Acoustic Kick CL.calmsynth"
set head decay 0.16
set head "top decay" 0.02
set drive drive 34
set "click level" dB -8
save "patches/drum/Dead Kick CL.calmsynth"
```

### 6.3. Wood Beater Kick

A wooden beater in place of felt: twice as hard, with the round blow, which has no felt's give, and more of it noise. The blow itself now carries the click, so the band pass is moved up to 5 kHz and turned down, keeping only the wood's edge. Metal and rock players choose it for the kick to cut through.

```calmsynth
load "patches/drum/Acoustic Kick CL.calmsynth"
setting beater blow round
set beater hardness 6000
set beater noise 0.2
set click cutoff 5000
set "click level" dB -12
save "patches/drum/Wood Beater Kick CL.calmsynth"
```

### 6.4. Boom Kick

A big, loose kick, lower and longer, with a deep pitch drop: the boom under a slow groove.

```calmsynth
load "patches/drum/Acoustic Kick CL.calmsynth"
set head frequency 45
set head decay 0.9
set tension decay 0.25
set "tension depth" maximum 10
set "voice sum" dB 5
save "patches/drum/Boom Kick CL.calmsynth"
```
