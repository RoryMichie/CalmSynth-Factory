# Kalimba

A kalimba is a row of steel tines, each clamped at one end over a bridge and flicked at its free end by a thumb, mounted on a hollow wooden box. A bar held at one end does not ring in a harmonic series: its second mode is at 6.27 times the first, two and a half octaves and a little more above the note, and its third at 17.5. That one bright, inharmonic overtone over a nearly pure note is the kalimba's sound. This tutorial builds the thumb, the tine, and the box from parts. Its ideas are the tine's mode shapes, which decide how strong that overtone is, and a body shared by every note.

## 1. Thumb and tine

Replace the starting oscillator, WT1, with a mallet, renamed thumb, 2500 Hz hard: a fleshy thumb with a little nail. Put a resonator between it and the voice sum, of kind tine: a bar held at one end, whose places run from the clamped end, 0, to the free tip, 1. Four modes are plenty.

The thumb pushes the tine at 0.7 of its length and the sound is heard at the tip. A mode is driven by how far it moves at the strike point, so the place sets the balance of the overtone: struck at 0.7, the second mode at 6.27 times the note starts 9 dB under the first; at 0.5 it would be louder than the first, and near the tip, at 0.95, 5 dB under. The second mode dies sooner than the first, as the top decay of 0.6 seconds makes it, so each note is a bright flick that settles onto a pure tone.

```calmsynth
new "Kalimba.calmsynth"
replace WT1 mallet
rename mallet1 thumb
set thumb hardness 2500
insert resonator before "voice sum" audio
rename resonator1 tine
setting tine kind tine
setting tine modes 4
set tine "strike point" 0.7
set tine "pickup point" 1
set tine "top decay" 0.6
```

## 2. Decay by the key

Long low tines ring longer than short high ones. A function of the key gives the decay, `8 * 0.15 ^ x`, from 8 seconds at the bottom of the keyboard to 1.2 at the top, about 3 seconds at C4, passed through unchanged into the tine's decay, which rests at 0.

```calmsynth
insert function free
rename "free fn1" "decay by key"
modulate note key "decay by key" x 0 1
setting "decay by key" formula "8 * 0.15 ^ x"
set tine decay 0
modulate "decay by key" out tine decay 1.2 8
```

## 3. The box

A kalimba's box has a sound hole, and the air in it resonates like a bottle, near 240 Hz, with a few weaker wooden modes above. A resonator with key tracking off, set to play once for all voices, is the box: three modes placed by the formula `n ^ 1.6`, at 240, 728, and 1393 Hz, ringing only 0.12 seconds. It is fed from the voice sum and heard 6 dB under the tines through a gain of its own. Notes near the box's resonance are louder: measured one at a time, C4 peaks 4 dB over G4 and 7 over C6, as on a real box kalimba, whose middle notes boom.

```calmsynth
insert resonator free
rename "free resonator1" box
setting box "key tracking" off
voicing box global
setting box kind formula
setting box modes 3
setting box "ratio formula" "n ^ 1.6"
set box frequency 240
set box decay 0.12
set box "top decay" 0.05
connect "voice sum" audio box audio
insert gain free
rename "free gain1" "box level"
connect box audio "box level" audio
connect "box level" audio master audio
set "box level" dB -6
```

## 4. Level, room, and macros

The voice sum's amplitude goes to 1 and its dB to 8.8, which brings the phrase to about -16 LUFS short-term. A room follows.

The first macro, nail, hardens the thumb by up to 5000 Hz, a fingernail's flick, which brings up the second and third modes: the centroid rises from about 390 Hz to 570, and the voice sum comes down 3 dB to keep the peaks level. The second, box resonance, lifts the box 8 dB, a bigger, hollower box, the voice sum coming down 5 dB. The third, space, opens the room.

```calmsynth
set "voice sum" amplitude 1
set "voice sum" dB 8.8
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 1.6
set room "pre-delay" 0.012
insert macro free
rename "free macro1" nail
modulate nail value thumb hardness 0 5000
modulate nail value "voice sum" dB 0 -3
insert macro free
rename "free macro1" "box resonance"
setting "box resonance" macro 2
modulate "box resonance" value "box level" dB 0 8
modulate "box resonance" value "voice sum" dB 0 -5
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.25
modulate space value room decay 0 2
save "patches/physical/Kalimba CL.calmsynth"
```

## 5. The family

### 5.1. Music Box

A music box is a steel comb whose teeth are plucked by pins on a turning drum: tines again, two octaves higher, plucked by hard steel, with the overtone ringing longer.

```calmsynth
load "patches/physical/Kalimba CL.calmsynth"
set tine pitch 24
set thumb hardness 8000
set tine "top decay" 1.2
set "voice sum" dB 9
save "patches/physical/Music Box CL.calmsynth"
```

### 5.2. Mbira Buzz

An mbira's soundboard carries bottle caps or shells that rattle whenever the tines ring, a sizzle that follows every note. White noise, band-passed around 4 kHz, goes into the room through a gain whose amplitude a level follower of the voice sum sets: when the tines ring the rattle sounds, and as they die it dies with them. The noise is made once for all voices, as one set of rattles sits on the board. Measured on C4, the rattle sits about 26 dB under the tine's partials. The rattle adds to the peaks, so the voice sum comes down 1.5 dB; the follower hears the quieter sum, and the rattle comes down with it.

```calmsynth
load "patches/physical/Kalimba CL.calmsynth"
insert "white noise" free
rename "free noise1" rattle
voicing rattle global
insert "band pass" free
rename "free filter1" "rattle band"
connect rattle audio "rattle band" audio
set "rattle band" cutoff 4000
set "rattle band" Q 1.5
insert gain free
rename "free gain1" buzz
connect "rattle band" audio buzz audio
connect buzz audio room audio
insert "level follower" free
rename "free level follower1" "tine level"
connect "voice sum" audio "tine level" audio
modulate "tine level" level buzz amplitude 0 1
set "voice sum" dB 7.3
save "patches/physical/Mbira Buzz CL.calmsynth"
```

### 5.3. Bright Kalimba

Flicked with the nail near the tip: the thumb at 6000 Hz and the strike point at 0.85, so the overtone at 6.27 times the note stands nearer the fundamental and the third mode is heard, a brighter, more metallic kalimba, with the voice sum 3 dB down for its sharper attack.

```calmsynth
load "patches/physical/Kalimba CL.calmsynth"
set thumb hardness 6000
set tine "strike point" 0.85
set "voice sum" dB 5.8
save "patches/physical/Bright Kalimba CL.calmsynth"
```
