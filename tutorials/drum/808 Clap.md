# 808 Clap

A handclap from a crowd is many hands landing a few milliseconds apart, and the TR-808 fakes the crowd with one burst of noise struck several times in quick succession. Its clap circuit is white noise through a band pass, opened by an envelope that snaps shut and is snapped open again three times, ten milliseconds apart, before a last, longer fall with a quiet tail after it. Those repeated strikes are the whole idea: one burst is a hiss, four close together are hands. Here the clap is built from the starting patch with the envelope drawn point by point, and set against a recording of the machine.

## 1. Noise through a band

The starting patch's oscillator, WT1, becomes white noise, and a band pass at 1050 Hz with a Q of 2.6 takes a narrow band of it. In the recording the clap's loudest third octaves are around 1 kHz, falling away on either side, and a band this narrow gives the noise a faint pitch, the 808 clap's hollow sound.

```calmsynth
new "808 Clap.calmsynth"
replace WT1 "white noise"
rename noise1 noise
insert "band pass" before "voice sum" audio
rename filter1 band
set band cutoff 1050
set band Q 2.6
```

## 2. The claps drawn

An MSEG is an envelope of as many points as it needs, each a level, a length in seconds, and a curve to the next. As a oneshot, with key tracking off, it plays its drawing once at each note at the seconds written. Here it is per voice, so every hit starts its own drawing, and its range is 0 to 1, so that a modulation's minimum is where the drawing is at nothing.

The drawing has nine points. Points 1, 3, and 5 are the three quick claps: each starts at full, and falls over 10 milliseconds along a fast-start curve, quickly at first as a struck sound does, to 0.12. Points 2, 4, and 6 have no length, so each is a jump straight back to full. Point 7 is the fourth clap, which falls for 0.11 seconds; point 8 is the tail, from 0.07 down to nothing over 0.13 seconds, in a straight line; point 9 is where the drawing rests, at nothing.

```calmsynth
insert mseg free
rename "free MSEG1" claps
voicing claps per-voice
setting claps mode oneshot
setting claps range "0 to 1"
setting claps "edge smoothing" none
setting claps retrigger "every note"
setting claps points 9
set claps "point 1 start" 1
set claps "point 1 length" 0.01
setting claps "point 1 curve" "fast start"
set claps "point 2 start" 0.12
set claps "point 2 length" 0
set claps "point 3 start" 1
set claps "point 3 length" 0.01
setting claps "point 3 curve" "fast start"
set claps "point 4 start" 0.12
set claps "point 4 length" 0
set claps "point 5 start" 1
set claps "point 5 length" 0.01
setting claps "point 5 curve" "fast start"
set claps "point 6 start" 0.12
set claps "point 6 length" 0
set claps "point 7 start" 1
set claps "point 7 length" 0.11
setting claps "point 7 curve" "fast start"
set claps "point 8 start" 0.07
set claps "point 8 length" 0.13
setting claps "point 8 curve" linear
set claps "point 9 start" 0
modulate claps audio "voice sum" amplitude 0 1
```

The drawing multiplies the voice sum's amplitude from 0 to 1. An MSEG does not keep its voice sounding after the key comes up, as an envelope does, so a clap struck with a short note would be cut off in its tail. An envelope playing one-shot, rising at once to a sustain of 1 and holding there for its decay of 1 second, also multiplies the voice sum's amplitude: it changes nothing while the drawing plays, and keeps the voice for a second however short the note.

```calmsynth
insert envelope free
rename "free env1" hold
modulate hold level "voice sum" amplitude 0 1
set hold attack 0
set hold sustain 1
set hold decay 1
set hold release 0.01
setting hold mode one-shot
```
 Measured in 2-millisecond steps, the patch's claps land at 0, 10, 20, and 30 milliseconds as the recording's do, and the band pass's cutoff and Q, the fourth clap's length, and the tail were fitted to the recording together, which brought the heard difference from 4.9 dB on average to 4.0.

## 3. Playing it

The note's velocity goes into the voice sum's dB, from -12 dB at the softest. As with the 808's other short sounds, a soft clipper after the voice sum rounds off the claps' peaks and a gain after it keeps the output's peaks under -3 dB; the voice sum's dB sets how hard it is pushed, and the loudness. The claps are short and far apart, so it is pushed hard: the heard difference to the recording goes from 4.0 dB to 4.5.

```calmsynth
modulate note velocity "voice sum" dB -12 0
insert "soft clipper" before master audio
rename distortion1 limit
set limit drive 0
insert gain before master audio
rename gain1 output
set output dB -6.5
set "voice sum" dB 35.5
```

## 4. Macros

Three macros: tail (macro 1), the quiet tail after the claps made longer and louder, the 808 clap's built-in room; spread, the claps drawn further apart, from 10 to 20 milliseconds, a looser crowd; and tone, the band raised for a brighter, thinner clap, with the voice sum taken down 4 dB as it goes, as the brighter band reads louder.

```calmsynth
insert macro free
rename "free macro1" tail
modulate tail value claps "point 8 start" 0 0.15
modulate tail value claps "point 8 length" 0 0.5
insert macro free
rename "free macro1" spread
setting spread macro 2
modulate spread value claps "point 1 length" 0 0.01
modulate spread value claps "point 3 length" 0 0.01
modulate spread value claps "point 5 length" 0 0.01
insert macro free
rename "free macro1" tone
setting tone macro 3
modulate tone value band cutoff 0 1200
modulate tone value "voice sum" dB 0 -4
save "patches/drum/808 Clap CL.calmsynth"
```

## 5. The family

Each of these starts from 808 Clap and changes a few things.

### 5.1. 808 Clap Tight

The claps closer together, 6 milliseconds apart, and no tail: a single, sharper snap, nearer one pair of hands.

```calmsynth
load "patches/drum/808 Clap CL.calmsynth"
set claps "point 1 length" 0.006
set claps "point 3 length" 0.006
set claps "point 5 length" 0.006
set claps "point 7 length" 0.07
set claps "point 8 start" 0
set "voice sum" dB 39
save "patches/drum/808 Clap Tight CL.calmsynth"
```

### 5.2. 808 Clap Room

The tail lengthened to half a second and raised, so the clap sounds in a small room, which a dry clap in a busy mix often needs and which this one carries with it.

```calmsynth
load "patches/drum/808 Clap CL.calmsynth"
set claps "point 8 start" 0.18
set claps "point 8 length" 0.5
set band Q 1.6
set "voice sum" dB 31
save "patches/drum/808 Clap Room CL.calmsynth"
```

### 5.3. 808 Maracas

The 808's maracas are the clap's idea turned inside out: one burst of noise, high and short, that swells rather than strikes. The band pass becomes a high pass at 7 kHz, and the drawing is redrawn: point 1 rises in a straight line from 0.1 to full over 16 milliseconds, point 2 falls from full along a fast-start curve over 11, and every point after it rests at nothing with no length. The recording swells for 15 milliseconds and is gone by 28, as this does. The soft clipper's oversampling is turned off: on noise this bright the filters that bring an oversampled clipper back to the host's rate ring far past its ceiling, and without them the clipper holds its peaks where they should be.

```calmsynth
load "patches/drum/808 Clap CL.calmsynth"
setting band response "high pass"
set band cutoff 7000
set band Q 0.7
set claps "point 1 start" 0.1
set claps "point 1 length" 0.016
setting claps "point 1 curve" linear
set claps "point 2 start" 1
set claps "point 2 length" 0.011
setting claps "point 2 curve" "fast start"
set claps "point 3 start" 0
set claps "point 3 length" 0
set claps "point 4 start" 0
set claps "point 5 start" 0
set claps "point 5 length" 0
set claps "point 6 start" 0
set claps "point 7 start" 0
set claps "point 7 length" 0
set claps "point 8 start" 0
set claps "point 8 length" 0
setting limit oversampling none
set "voice sum" dB 24
save "patches/drum/808 Maracas CL.calmsynth"
```

The clap's macros come with it and still mean something: tail adds a tail after the shake, spread lengthens its swell, and tone moves the high pass up.

