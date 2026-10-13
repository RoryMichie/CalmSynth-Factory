# Tuned Marimba

A marimba bar is not a plain bar. A plain wooden bar free at both ends rings at 1, 2.76, and 5.40 times its note, which sounds glassy and out of tune with itself; a marimba maker carves an arch out of the bar's underside until its second mode falls to four times the note and its third near ten, two octaves and a major third above. That tuning is most of the marimba's sound, and the resonator pipe hung under each bar is the rest. This tutorial builds both from parts, a mallet into a resonator whose modes are placed by formula and a one-mode tube after it, beside the instrument kit's marimba, whose bar is the plain one.

## 1. The mallet and the carved bar

Replace the starting oscillator, WT1, with a mallet, and put a resonator between it and the voice sum. A mallet gives one blow a note, as long as it is in touch with the bar: 3000 Hz is a hard rubber mallet, a third of a millisecond, which drives the bar fully up to about 1500 Hz and not at all from 6000. Softer notes are struck more softly and with a softer mallet, by the mallet's dynamics and stiffening, with nothing connected.

The resonator's kind is formula, so its modes go where its ratio formula puts them: `(3 * n ^ 2 - 3 * n + 2) / 2` gives 1, 4, 10, and 19 for the first four modes, the carved bar's tuning. Four modes are enough; the mallet barely reaches the fourth.

```calmsynth
new "Tuned Marimba.calmsynth"
replace WT1 mallet
rename mallet1 mallet
set mallet hardness 3000
insert resonator before "voice sum" audio
rename resonator1 bar
setting bar kind formula
setting bar "ratio formula" "(3 * n ^ 2 - 3 * n + 2) / 2"
setting bar modes 4
```

The resonator rings on after the key until it has died away and holds its voice while it does, so the patch needs no envelope.

## 2. The tube

Under each bar hangs a pipe closed at the bottom, a quarter of the note's wavelength long, which rings at the note and so takes up the bar's fundamental and sings it on after the stroke. A second resonator with a single mode at the note is that pipe: a closed tube of one mode, ringing 0.3 seconds, fed from the bar and heard beside it. Its level formula of 0.3 sets how strongly the bar drives it.

```calmsynth
insert resonator free
rename "free resonator1" tube
setting tube kind "closed tube"
setting tube modes 1
setting tube "level formula" "0.3"
set tube decay 0.3
connect bar audio tube audio
connect tube audio "voice sum" audio
```

## 3. Decay by the key

A long bass bar rings for seconds and a short treble bar for a fraction of one. A function of the key gives the bar's decay: the note's key, modulated into the function's x from 0 to 1, brings the whole keyboard to 0 to 1, and the formula `3 * 0.08 ^ x` falls from 3 seconds at the bottom to 0.24 at the top, 0.9 seconds at C4. The bar's decay rests at 0 and the function's output adds, mapped from its own lowest and highest to the same numbers, so it passes through unchanged. A second function does the same for the top decay, from 0.8 seconds to 0.16, so the upper modes always die first. The decay's modulation is renamed so a variation can rescale it.

```calmsynth
insert function free
rename "free fn1" "decay by key"
modulate note key "decay by key" x 0 1
setting "decay by key" formula "3 * 0.08 ^ x"
set bar decay 0
modulate "decay by key" out bar decay 0.24 3
rename mod2 "decay range"
insert function free
rename "free fn1" "top decay by key"
modulate note key "top decay by key" x 0 1
setting "top decay by key" formula "0.8 * 0.2 ^ x"
set bar "top decay" 0
modulate "top decay by key" out bar "top decay" 0.16 0.8
```

## 4. Level, room, and macros

The parts are per voice, so the voice sum's dB sets the level: 15.5 dB brings the phrase to about -18 LUFS short-term with its true peak near -4 dBTP. A small room follows. The yarn macro softens the mallet by 2300 Hz, down to 700, and lifts the level by up to 4 dB as it does; its two modulations are renamed for the variations. The space macro opens the room.

```calmsynth
set "voice sum" dB 15.5
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 1.6
set room "pre-delay" 0.012
insert macro free
rename "free macro1" yarn
modulate yarn value mallet hardness 0 -2300
rename mod4 "yarn depth"
modulate yarn value "voice sum" dB 0 4
rename mod4 "yarn lift"
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.3
modulate space value room decay 0 2.5
save "patches/physical/Tuned Marimba CL.calmsynth"
```

## 5. The family

Each starts from Tuned Marimba.

### 5.1. Xylophone

A xylophone's bars are carved to a different tuning, the second mode at three times the note, a twelfth above, which is what makes it sound hard and bright where the marimba is round. The ratio formula `2 * n - 1` gives 1, 3, 5, and 7. It sounds an octave higher, its bars are harder and ring half as long, and its pipes are quieter. Its decay is rescaled through the decay range, so the same curve over the keys now runs from 1.5 seconds to 0.12. A softened xylophone loses its bright upper modes and with them more of its level than the marimba does, so the yarn macro lifts it by up to 7 dB.

```calmsynth
load "patches/physical/Tuned Marimba CL.calmsynth"
setting bar "ratio formula" "2 * n - 1"
set bar pitch 12
setting tube "level formula" "0.15"
set "decay range" minimum 0.12
set "decay range" maximum 1.5
set "yarn lift" maximum 7
save "patches/physical/Xylophone CL.calmsynth"
```

### 5.2. Bass Marimba

An octave down, with a softer mallet at 1200 Hz and bars that ring well over half again as long (from 5 seconds at the bottom), the low register of a five-octave concert marimba, where the pipes are long and the notes hum. The yarn macro's depth is cut to 900 Hz so that at its top the mallet is still 300 Hz.

```calmsynth
load "patches/physical/Tuned Marimba CL.calmsynth"
set bar pitch -12
set mallet hardness 1200
set "yarn depth" maximum -900
set "decay range" minimum 0.4
set "decay range" maximum 5
set "voice sum" dB 17.5
save "patches/physical/Bass Marimba CL.calmsynth"
```

### 5.3. Bouncing Mallets

A mallet let fall on a bar bounces. With a bounce time of 0.09 seconds and a bounciness of 0.6, each note is followed by a few quicker, softer, duller strokes, each 0.6 of the one before in strength and in the time to the next, like a ball coming to rest, sooner for a softer note as from a lower drop. The bounces add to each note's level, so the voice sum comes down 2.5 dB.

```calmsynth
load "patches/physical/Tuned Marimba CL.calmsynth"
set mallet "bounce time" 0.09
set mallet bounciness 0.6
set "voice sum" dB 13
save "patches/physical/Bouncing Mallets CL.calmsynth"
```
