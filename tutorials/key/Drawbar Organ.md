# Drawbar Organ

A tonewheel organ is additive synthesis played with the hands: each drawbar is one sine at one harmonic of the note, pulled out in nine steps of about 3 dB each. A registration, written as nine digits such as 888000000, is a spectrum, and a spectrum is a frame. This tutorial writes five classic registrations as five frames of one table, from a soft flute to every drawbar out, so a macro pulls the drawbars from one registration into the next.

## 1. A wavetable oscillator an octave down

The drawbars are named in feet, the lengths of organ pipes: 8' sounds the note played, 16' an octave below, 4' an octave above. The lowest drawbar, 16', is the table's first harmonic, so the oscillator plays an octave below the key and the 8' is its second harmonic. The nine drawbars, in their order on the organ, are these harmonics of the 16':

* 16' the 1st, 5 1/3' the 3rd, 8' the 2nd, 4' the 4th
* 2 2/3' the 6th, 2' the 8th, 1 3/5' the 10th, 1 1/3' the 12th, 1' the 16th

```calmsynth
new "Drawbar Organ.calmsynth"
replace VA1 wavetable
set WT1 pitch -12
```

## 2. Five registrations, by harmonic formula

Each registration is one frame, written by a harmonic formula on that frame alone. A comparison is 1 where it holds and 0 where it does not, so `(h == 2)` is the 8' drawbar all the way out, and `(h == 3) * db(-15)` the 5 1/3' at 3, five steps of 3 dB in from full. A drawbar at 8 is an amplitude of 1.

1. 00 8000 000, the flute: the 8' alone, a sine at the note.
2. 83 8000 000, the ballad: 16' and 8' full, 5 1/3' at 3.
3. 88 8000 000, the jazz organ's registration: the three lowest drawbars full.
4. 88 8888 000: the lower six full, bright and solid.
5. 88 8888 888: every drawbar out, the full organ.

The organ's tonewheels turn freely, with no fixed phase between them, so the phase formula is `rand`, a phase drawn for each harmonic. Phases are not heard on a steady tone, but they set the peak: nine sines all starting together in sine phase peak at 5.8, and at random phases far less, which leaves more room before the patch clips.

On a real organ pulling more drawbars makes it louder. Here each frame is divided by the square root of the power its drawbars add up to, so every registration has the power of one sine at full scale, and the macro moves the colour while the level holds: n drawbars all at 8 are divided by the square root of n, and the ballad's two full drawbars and one at 3 by the square root of 2 plus db(-30), the third's power.

```calmsynth
table harmonics WT1 "h == 2" --phase rand --frames 1
table harmonics WT1 "((h == 1) + (h == 2) + (h == 3) * db(-15)) / sqrt(2 + db(-30))" --phase rand --frames 2
table harmonics WT1 "if(h <= 3, 1, 0) / sqrt(3)" --phase rand --frames 3
table harmonics WT1 "if(h <= 4 or h == 6 or h == 8, 1, 0) / sqrt(6)" --phase rand --frames 4
table harmonics WT1 "if(h <= 4 or (h % 2 == 0 and h <= 12) or h == 16, 1, 0) / sqrt(9)" --phase rand --frames 5
table rename WT1 "Drawbar Registrations"
table save WT1 "wavetables/Drawbar Registrations.wav"
table show WT1
```

`table show` gives every frame an RMS of 0.707, a sine's, and peaks from 1 for the flute to 1.9 for the full organ, where the random phases still let some harmonics meet.

With five frames the frame input reaches frame 1 at 0, frame 2 at 0.25, frame 3 at 0.5, frame 4 at 0.75, and frame 5 at 1. Between two frames each harmonic slides from one level to the other, which is what pulling a drawbar does. The patch rests on the jazz registration.

```calmsynth
set WT1 frame 0.5
```

## 3. An organ's envelope

An organ speaks at once and stops at once: the envelope is a gate with a 5 millisecond attack, a sustain of 1, and a release of 40 milliseconds, enough to take the click off a key let go.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.005
set "amp env" sustain 1
set "amp env" release 0.04
```

## 4. The rotary speaker

The organ's sound is half its Leslie, a horn and a drum spun inside a cabinet: the turning horn moves toward and away from the listener, so the pitch wavers a little and the level swells and falls. A sine inserted free at 0.8 Hz, the Leslie's slow speed, the chorale, moves the pitch by 0.06 semitones either way and the voice sum's dB by 2 either way. A chorus after the voice sum spreads it across the two sides, as the cabinet does in a room.

```calmsynth
insert sine free
rename "free VA1" rotor
set rotor frequency 0.8
modulate rotor audio WT1 pitch -0.06 0.06
modulate rotor audio "voice sum" dB -2 2
insert chorus before master audio
```

## 5. Overdrive and room

An organ played through a driven amplifier thickens and growls. A soft clipper before the output, at no drive, hardly touches the organ, whose peaks are 6 dB under full scale; a macro drives it. The clipper's output can reach full scale however hard it is driven, so the harder it is driven the louder it is: a gain after it, "drive trim", takes the level back down as the drive goes up. A short reverb with a mix of 0.1 puts the organ in a room.

```calmsynth
insert "soft clipper" before master audio
rename distortion1 overdrive
set overdrive drive 0
insert gain before master audio
rename gain1 "drive trim"
insert reverb before master audio
set reverb1 decay 1.5
set reverb1 mix 0.1
set "voice sum" dB -3
```

## 6. Macros

* drawbars: pulls the registration from jazz through 88 8888 000 to every drawbar out, adding 0 to 0.5 to the frame.
* rotor: speeds the rotor from the chorale's 0.8 Hz to the tremolo's 6.8 Hz, as the Leslie's switch does, though here every speed between is there too.
* drive: drives the soft clipper by up to 18 dB, and turns the drive trim down by up to 13 dB, so the organ grows thicker without growing much louder.
* space: brings the reverb's mix up by 0.25.

```calmsynth
insert macro free
rename "free macro1" drawbars
modulate drawbars value WT1 frame 0 0.5
insert macro free
rename "free macro1" "rotor speed"
setting "rotor speed" macro 2
modulate "rotor speed" value rotor frequency 0 6
insert macro free
rename "free macro1" drive
setting drive macro 3
modulate drive value overdrive drive 0 18
modulate drive value "drive trim" dB 0 -13
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
save "patches/key/Drawbar Organ CL.calmsynth"
```

## 7. The family

### 7.1. Drawbar Flute Organ

The frame at 0, the 8' alone: the soft flute registration of a ballad's verse. The drawbars macro now pulls it through the ballad registration to the jazz one.

```calmsynth
load "patches/key/Drawbar Organ CL.calmsynth"
set WT1 frame 0
save "patches/key/Drawbar Flute Organ CL.calmsynth"
```

### 7.2. Drawbar Organ Percussion

The jazz organ's percussion is one more sine, the 2 2/3' at the third harmonic of the note, struck with each key and dying in a fifth of a second: the click and ping at the front of each note. A sine inserted free is an LFO, so it is made a note's sound: per voice, following the key, smoothed, at 19 semitones up, which on the organ's tempered tonewheels is what the 2 2/3' plays. A gain with an envelope on its amplitude strikes it; its own envelope is exponential, so the 0.6 seconds is its fall of 60 dB, most of it in the first fifth of a second.

```calmsynth
load "patches/key/Drawbar Organ CL.calmsynth"
insert sine free
rename "free VA1" percussion
voicing percussion per-voice
setting percussion "key tracking" 1
setting percussion "edge smoothing" smooth
set percussion pitch 19
insert gain free
rename "free gain1" "percussion level"
connect percussion audio "percussion level" audio
connect "percussion level" audio "voice sum" audio
set "percussion level" dB -4
insert envelope free
rename "free env1" "percussion env"
modulate "percussion env" level "percussion level" amplitude 0 1
setting "percussion env" "decay shape" exponential
set "percussion env" attack 0.001
set "percussion env" decay 0.6
set "percussion env" sustain 0
set "percussion env" release 0.6
save "patches/key/Drawbar Organ Percussion CL.calmsynth"
```

### 7.3. Drawbar Organ Fast Rotor

The rotor at its fast speed, the tremolo, and a little overdrive: the rock organ's whirl.

```calmsynth
load "patches/key/Drawbar Organ CL.calmsynth"
set rotor frequency 6.8
set overdrive drive 6
set "drive trim" dB -5
save "patches/key/Drawbar Organ Fast Rotor CL.calmsynth"
```
