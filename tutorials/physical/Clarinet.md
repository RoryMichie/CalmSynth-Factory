# Clarinet

A clarinet is a reed on a cylindrical bore. The reed is a valve that the player's breath pushes shut and the bore's returning wave pushes open; the bore, closed at the reed and open at the bell, resonates only at the odd harmonics of its note, so the reed is pulled into a tone with strong first, third, and fifth harmonics and almost no even ones. The instrument kit's clarinet preset is that loop in one module, a reed on a bore closed at the mouth, and this tutorial plays it as it comes, with a level, a room, a breath noise macro, and vibrato.

## 1. The kit

Remove the starting oscillator, WT1, and put the clarinet before the voice sum's audio input. Nothing else is needed for the note to sound: the reed blows while the key is held, starting and stopping over 15 ms as a tongue does, and the bore's loss and bell are pairs that change over the keyboard so every key from A1 up speaks within 2 cents. A note harder than 0.7 is blown up to a tenth harder and so a little brighter; a softer one is quieter, by the dynamics, 14 dB at the lowest velocity.

```calmsynth
new "Clarinet.calmsynth"
remove WT1
insert clarinet before "voice sum" audio
rename "instrument kit1" clarinet
```

Measured at C4, the third harmonic is 8 dB under the first and the fifth 17 dB under, while the even harmonics are 35 dB and more under it: the hollow, woody sound of a clarinet's low register.

## 2. Level and room

The kit's audio comes from its shared half, which the voice sum adds as it is: a gain after the voice sum sets the level. A blown note has little attack, so its true peak sits only about 5 dB over its loudness and the phrase reads about -15.5 LUFS short-term at 6 dB. A small room follows.

```calmsynth
insert gain before master audio
rename gain1 level
set level dB 6
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 1.8
set room "pre-delay" 0.02
```

## 3. Vibrato, ready for a macro

A sine LFO at 5 Hz modulates the kit's pitch, through a modulation of 0 to 0 semitones: it does nothing until its depth is opened, which the second macro does. Renaming the modulation to "vibrato depth" lets the macro reach its minimum and maximum.

```calmsynth
insert sine free
rename "free VA1" vibrato
set vibrato frequency 5
modulate vibrato audio clarinet pitch 0 0
rename mod1 "vibrato depth"
```

## 4. Macros

The first macro, breath, adds up to 0.3 to the reed's noise, the turbulence that rides on the breath: a breathier, airier tone, the centroid rising from about 470 Hz to 660. The second, vibrato amount, opens the vibrato's depth to 0.2 semitones either side, a pitch moving 36 cents from top to bottom five times a second at its top. The third, space, opens the room by up to 0.2 more mix and 1.5 seconds more decay, less than on a struck instrument, since a reverb fed a held note builds up.

```calmsynth
insert macro free
rename "free macro1" breath
modulate breath value clarinet noise 0 0.3
insert macro free
rename "free macro1" "vibrato amount"
setting "vibrato amount" macro 2
modulate "vibrato amount" value "vibrato depth" minimum 0 -0.2
modulate "vibrato amount" value "vibrato depth" maximum 0 0.2
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.2
modulate space value room decay 0 1.5
save "patches/physical/Clarinet CL.calmsynth"
```

The kit is left polyphonic. Played mono, a new note retunes the bore of the note still sounding, and a jump of a fourth gave a click about 8 dB over the note; separate voices give each note its own bore and start.

## 5. The family

### 5.1. Bass Clarinet

An octave down. The kit's pairs are taken at the key played, not at the pitch, so a bass clarinet an octave under each key uses the loss and bell of the key's own register on a bore twice as long; it speaks on every C from C2 to C5 within 2 cents, and comes out louder, so the level comes down.

```calmsynth
load "patches/physical/Clarinet CL.calmsynth"
set clarinet pitch -12
set level dB 1.6
save "patches/physical/Bass Clarinet CL.calmsynth"
```

### 5.2. Blown Bars

Any exciter acts on any part. The reed, given a bar of modes in place of the bore, holds the bar's lowest mode in a steady tone: a sustained, nearly pure note, with its second and third harmonics 25 to 35 dB under it, like a soft organ flue pipe that was once a marimba bar.

```calmsynth
load "patches/physical/Clarinet CL.calmsynth"
setting clarinet part bar
set level dB 5
save "patches/physical/Blown Bars CL.calmsynth"
```

### 5.3. Breathy Clarinet

The breath macro's sound as a starting point: the reed's noise at 0.2 instead of 0.05, so the turbulence of the breath rides on every note, a soft, airy jazz clarinet. The macro still adds up to 0.3 more.

```calmsynth
load "patches/physical/Clarinet CL.calmsynth"
set clarinet noise 0.2
save "patches/physical/Breathy Clarinet CL.calmsynth"
```
