# Vibraphone

A vibraphone is a marimba made of aluminium, its bars carved to the same tuning (the second mode at four times the note, the third at ten), ringing for many seconds instead of one, with a felt damper bar under the keys that the player lifts with a pedal. Its name is its motor: in the top of each resonator pipe sits a disc on a spinning shaft, and as the discs turn they open and close the pipes, so the pipes' share of the sound swells and fades several times a second while the bar's own ring stays steady. This tutorial builds the bar, the pipe, the damper, and the motor from parts, and the motor is its idea: the tremolo is on the pipe, not on the whole note.

## 1. Mallet and bar

A mallet into a resonator, as in Tuned Marimba: the resonator's kind is formula and its ratio formula `(3 * n ^ 2 - 3 * n + 2) / 2` puts four modes at 1, 4, 10, and 19 times the note. The mallet is a cord-wound one at 1800 Hz, which rings the second mode and barely the third.

The resonator's damper is switched on. When a key comes up the bar's modes fall in the damped decay, 0.15 seconds, as the felt bar presses against them; while the key is held, or the sustain pedal is down, they ring at their full decay. The pedal reaches the damper with nothing wired.

```calmsynth
new "Vibraphone.calmsynth"
replace WT1 mallet
rename mallet1 mallet
set mallet hardness 1800
insert resonator before "voice sum" audio
rename resonator1 bar
setting bar kind formula
setting bar "ratio formula" "(3 * n ^ 2 - 3 * n + 2) / 2"
setting bar modes 4
setting bar damper on
set bar "damped decay" 0.15
```

## 2. Decay by the key

Aluminium rings far longer than rosewood. A function of the key gives the decay, `12 * 0.15 ^ x`, from 12 seconds at the bottom of the keyboard to 1.8 at the top, about 4.5 seconds at C4, with the bar's decay resting at 0 and the function's output passed through unchanged. The top decay is 0.8 seconds on every key, so the bright modes are gone within a second and the note rings on as nearly a sine.

```calmsynth
insert function free
rename "free fn1" "decay by key"
modulate note key "decay by key" x 0 1
setting "decay by key" formula "12 * 0.15 ^ x"
set bar decay 0
modulate "decay by key" out bar decay 1.8 12
set bar "top decay" 0.8
```

## 3. The pipe and the motor

The pipe is a resonator of one mode, a closed tube at the note, fed from the bar and ringing 0.3 seconds. Its level formula of 0.6 makes it the larger share of the fundamental once it has rung up.

The pipe goes to the voice sum through a gain, the motor, whose amplitude is multiplied by a sine LFO turning at 4 Hz from 0.1 to 1: the pipe almost closed, then fully open, four times a second. The LFO is a free sine, so it is one oscillator for all voices, as one shaft turns every disc: every note of a chord swells together, in step. Only what passes through the pipe moves. The bar's direct sound, which carries all the upper modes, goes straight to the voice sum and stays steady, which is why a vibraphone's tremolo is heard most on its fundamental.

```calmsynth
insert resonator free
rename "free resonator1" tube
setting tube kind "closed tube"
setting tube modes 1
setting tube "level formula" "0.6"
set tube decay 0.3
connect bar audio tube audio
insert gain free
rename "free gain1" motor
connect tube audio motor audio
connect motor audio "voice sum" audio
insert sine free
rename "free VA1" "motor disc"
set "motor disc" frequency 4
modulate "motor disc" audio motor amplitude 0.1 1
```

Measured on a held C4, the level moves 7.9 dB at 4 Hz, in the bass and low mids only; the band holding the second mode, at 1 kHz, is steady.

## 4. Level, room, and macros

The voice sum's dB sets the level, 10.5 dB, and a room follows. The first macro, motor speed, adds up to 6 Hz to the discs, from a slow 4 Hz shimmer to a fast 10 Hz flutter. The second, space, opens the room.

```calmsynth
set "voice sum" dB 10.5
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 2
set room "pre-delay" 0.015
insert macro free
rename "free macro1" "motor speed"
modulate "motor speed" value "motor disc" frequency 0 6
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value room mix 0 0.3
modulate space value room decay 0 2.5
save "patches/physical/Vibraphone CL.calmsynth"
```

## 5. The family

### 5.1. Vibraphone No Motor

Many players leave the motor off for a plainer, purer tone. Removing the motor disc removes its modulation with it, and the motor gain then passes the pipe at 1; the motor speed macro, with nothing left to move, goes too, and space becomes the first macro.

```calmsynth
load "patches/physical/Vibraphone CL.calmsynth"
remove "motor disc"
remove "motor speed"
setting space macro 1
set "voice sum" dB 8.5
save "patches/physical/Vibraphone No Motor CL.calmsynth"
```

### 5.2. Bowed Vibraphone

A vibraphone bar can be bowed with a double-bass bow along its end, and it sings a pure, swelling tone. Replacing the mallet with a bow, and wiring the bar's sound back to the bow's string input, makes a loop the patch closes a sample late: the bow hears how the bar moves under it and grips and slips against it. A speed of 0.3 at a force of 0.8 speaks within about a fifth of a second and holds as long as the key is held; the damper still stops it when the key comes up, and the motor still turns.

```calmsynth
load "patches/physical/Vibraphone CL.calmsynth"
replace mallet bow
rename mallet bow
connect bar audio bow string
set bow velocity 0.3
set bow force 0.8
set "voice sum" dB 2.7
save "patches/physical/Bowed Vibraphone CL.calmsynth"
```

### 5.3. Fast Motor Vibraphone

The motor set fast, 8 Hz, the shimmering, nervous vibrato of 1930s vibraphone records, where the motor ran at one speed and that speed was quick. The motor speed macro still adds up to 6 Hz more.

```calmsynth
load "patches/physical/Vibraphone CL.calmsynth"
set "motor disc" frequency 8
save "patches/physical/Fast Motor Vibraphone CL.calmsynth"
```
