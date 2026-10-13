# Triangle

A triangle is a steel rod bent into three sides, open at one corner, hung from a loop and struck with a steel beater. A straight steel bar rings at 1, 2.76, 5.40 times its lowest mode; bending it couples its ways of moving, so the triangle's modes come out many and crowded, close to whole multiples but none exactly, and no one of them is heard as the note. What is heard is a bright shimmer that hangs for seconds. Its other half is the player's free hand: closing it round the triangle stops the ring, so the triangle in forró or salsa is a pattern of open and muted strokes. Here the triangle is a resonator of the formula kind, and its damper, which comes down when the key comes up, is the hand: a key held rings, a key tapped is muted.

## 1. A steel beater on a bent bar

The starting patch's oscillator, WT1, becomes a mallet, the beater, and a resonator goes after it, the triangle. A hardness of 12000 Hz is steel on steel, a twelfth of a millisecond, which rings the triangle up to the top of hearing; a tenth of the blow is noise, the clink.

```calmsynth
new "Triangle.calmsynth"
replace WT1 mallet
rename mallet1 beater
set beater hardness 12000
set beater noise 0.1
set beater amplitude 4
insert resonator before "voice sum" audio
rename resonator1 triangle
setting triangle kind formula
setting triangle modes 64
setting triangle "key tracking" off
set triangle frequency 500
setting triangle "ratio formula" "n ^ 1.05 + 0.25 * rand"
setting triangle "level formula" "min(1, n / 8) / sqrt(n)"
set triangle decay 6
set triangle "top decay" 3
```

The ratio formula stretches the whole multiples a little, by the power 1.05, and moves each by up to a quarter of the lowest at random, `rand` being a draw from -1 to 1 different for each mode, so the modes are crowded and near-harmonic but not a series. The level formula brings the lowest seven up gradually, so the triangle's low modes, which a thin rod hardly radiates, stay under the shimmer, and the rest fall gently. With decays of 6 seconds and 3 at 4 kHz a held stroke hangs for seconds, its brightness falling from near 5 kHz to near 1.3 over three.

## 2. The hand

With the damper on, the triangle rings at its decay while the key is held and at its damped decay once the key comes up. A damped decay of 0.08 seconds is a hand closing round the rod. A triangle is one triangle, so the patch is mono with retriggering: each stroke lands on the ringing rod.

```calmsynth
setting triangle damper on
set triangle "damped decay" 0.08
mono retrigger
```

Played as a pattern, the short notes are muted ticks and the held notes ring, so the rhythm is in how long each key is held.

## 3. Level and a room

```calmsynth
set "voice sum" dB 1.5
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 1.2
set room mix 0.08
```

## 4. Macros

Ring lengthens the open triangle by up to 6 seconds at its lowest mode and 4 at 4 kHz. Hand loosens the hand: up to half a second more of damped decay, so muted strokes ring a little before they stop. Room brings the room up. The ring macro's two modulations and the room's hold on the voice sum are renamed, so the family can change how far they reach.

```calmsynth
insert macro free
rename "free macro1" ring
modulate ring value triangle decay 0 6
rename mod1 "ring length"
modulate ring value triangle "top decay" 0 4
rename mod1 "ring top"
insert macro free
rename "free macro1" hand
setting hand macro 2
modulate hand value triangle "damped decay" 0 0.5
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 3
modulate "room amount" value room mix 0 0.3
modulate "room amount" value room decay 0 1.5
modulate "room amount" value "voice sum" dB 0 -2
rename mod4 "room level"
save "patches/drum/Triangle CL.calmsynth"
```

## 5. The family

Each starts from Triangle.

### 5.1. Small Triangle

A small triangle of thinner rod: higher, and fading sooner.

```calmsynth
load "patches/drum/Triangle CL.calmsynth"
set triangle frequency 1000
set triangle decay 3.5
set triangle "top decay" 2
set "voice sum" dB 6.5
save "patches/drum/Small Triangle CL.calmsynth"
```

### 5.2. Finger Cymbals

Finger cymbals, the zills of belly dance, are two small thick brass discs struck rim to rim: a clear, high, bell-like ring with few modes. The formula takes the first modes of a thick disc, at 1, 2, 3.3, and 5 times the lowest, which the ratio formula gives by a square law; the rim is struck with the other rim, as hard as steel. A few clear tones fill a room more than a shimmer does, so the room macro takes the dry sound down 6 dB as it comes up.

```calmsynth
load "patches/drum/Triangle CL.calmsynth"
setting triangle modes 6
set triangle frequency 2400
setting triangle "ratio formula" "0.35 + 0.48 * n + 0.17 * n ^ 2"
setting triangle "level formula" "1 / n"
set triangle decay 4
set triangle "top decay" 2.5
set "room level" maximum -6
set "voice sum" dB 0.5
save "patches/drum/Finger Cymbals CL.calmsynth"
```

### 5.3. Sleigh Bells

Sleigh bells are many small closed bells on a strap, each with a loose ball inside; shaking the strap rattles every ball at once. The beater's bounces are the balls, a long scatter of strikes, and the bells are the triangle's crowded modes moved up high and dying in a quarter of a second, so each stroke is a jingle rather than a ring; the damper is off, as the bells are never held, and the ring macro reaches less than half a second further.

```calmsynth
load "patches/drum/Triangle CL.calmsynth"
set beater "bounce time" 0.015
set beater bounciness 0.93
set beater noise 0.5
set triangle frequency 2200
set triangle decay 0.25
set triangle "top decay" 0.2
setting triangle damper off
set "ring length" maximum 0.4
set "ring top" maximum 0.3
set "voice sum" dB 13.1
save "patches/drum/Sleigh Bells CL.calmsynth"
```
