# Tape Stop

A tape stop is a turntable or tape machine losing power: the music slows, its pitch sliding down to nothing, and stops. A delay does it exactly. A delay whose time is growing reads the sound from further and further back, so it plays slower than the sound is written: at every moment the pitch is multiplied by one less the rate at which the delay's time grows. The idea of this tutorial is to draw that time as an MSEG so that the rate climbs evenly from 0 to 1, and the pitch falls evenly from the note to nothing, as a platter slowing under constant friction does.

## 1. The sound to stop

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Any sound will do; here it is two saws an octave apart, a tenth of a semitone apart in tune, through a low pass at 2500 Hz, held at full level while the key is down.

```calmsynth
new "Tape Stop.calmsynth"
replace WT1 saw
insert saw beside VA1
set VA2 pitch -12
set VA1 pitch 0.1
insert "low pass" before "voice sum" audio
rename filter1 filter
set filter cutoff 2500
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" sustain 1
set "amp env" release 0.1
set "voice sum" dB -10
```

## 2. The tape

A delay before the voice sum's audio, after the filter, is the tape. Its time rests at 0, a single sample, so it passes the sound unchanged until something moves it. Its longest is set to 3 seconds, room for the slowest stop the macros reach.

```calmsynth
insert delay before "voice sum" audio
rename delay1 tape
setting tape longest 3
set tape time 0
```

## 3. Drawing the stop

The pitch is 1 less the rate the time grows, so for the pitch to fall in a straight line from 1 to 0 over a stop of T seconds, the time must grow as t squared over 2T, t being the seconds since the stop began: its rate then climbs evenly from 0 to 1 and it reaches T over 2 at the end. An MSEG draws it. Inserted free it is an LFO; made per voice, starting on every note, and one-shot, it is an envelope of any shape. Its range is set to 0 to 1, so a modulation's minimum is at its level of 0.

Three points: the first at 0 for 2 seconds, a bar at 120, while the sound plays as it is; the second also at 0, a stop of 1 second along the formula t squared; and the third at 1, where it stays. Into the tape's time from 0 to 0.5 seconds, that is T over 2 with T of 1 second: the pitch falls from the note to nothing over half a bar.

With tempo sync on, the MSEG's seconds are divided by the tempo over 120, so the hold is a bar and the stop half a bar at any tempo. The tape's time must be synced too, or at a faster tempo the stop would end with the time still growing faster than the sound, and the tape would run backwards.

```calmsynth
insert mseg free
rename "free MSEG1" stop
voicing stop per-voice
setting stop retrigger "every note"
setting stop mode oneshot
setting stop range "0 to 1"
setting stop "tempo sync" on
setting stop points 3
set stop "point 1 start" 0
set stop "point 1 length" 2
set stop "point 2 start" 0
set stop "point 2 length" 1
setting stop "point 2 curve" formula
setting stop "point 2 formula" "t ^ 2"
set stop "point 3 start" 1
modulate stop audio tape time 0 0.5
rename mod2 "wind down"
setting tape "tempo sync" on
```

Tapping the tape's time shows it at 0 for the first two seconds, rising to 0.5 at three, and held there.

## 4. Running out

When the MSEG reaches its last point the time stops growing, and the pitch would jump back to the note. The same MSEG ends the sound: a gain after the tape, its amplitude multiplied by a function of the MSEG's level, min(1, 20 times (1 less x)). It is 1 for all of the drawing until the level passes 0.95, then falls to 0 at 1. By the formula t squared, that is the last 2.5 percent of the stop, 25 milliseconds, where the pitch is already a fortieth of the note's: below hearing, so the end is a silence, not a click.

```calmsynth
insert gain before "voice sum" audio
rename gain1 "tape level"
insert function free
rename "free fn1" "run out"
setting "run out" formula "min(1, 20 * (1 - x))"
modulate stop audio "run out" x 0 1
modulate "run out" out "tape level" amplitude 0 1
```

## 5. Macros

Stop time adds up to 3 seconds to the stop, and up to 1.5 to the tape's time at its end, so the time always ends at T over 2 and the pitch always reaches nothing: from half a bar to two bars. Hold adds up to 2 seconds before the stop, so it falls a bar later. Tone adds up to 6000 Hz to the filter's cutoff.

```calmsynth
insert macro free
rename "free macro1" "stop time"
modulate "stop time" value stop "point 2 length" 0 3
modulate "stop time" value "wind down" maximum 0 1.5
insert macro free
rename "free macro1" hold
setting hold macro 2
modulate hold value stop "point 1 length" 0 2
insert macro free
rename "free macro1" tone
setting tone macro 3
modulate tone value filter cutoff 0 6000
save "patches/fx/Tape Stop CL.calmsynth"
```

## 6. The family

Each of these starts from Tape Stop and changes one thing or a few.

### 6.1. Tape Stop Fast

The stop in a quarter of a second, an eighth note at 120, with the time ending at 0.125: the record brake of a DJ cutting the track for a drop.

```calmsynth
load "patches/fx/Tape Stop CL.calmsynth"
set stop "point 2 length" 0.25
set "wind down" maximum 0.125
save "patches/fx/Tape Stop Fast CL.calmsynth"
```

### 6.2. Tape Start

The stop played backwards is the tape coming up to speed. For the pitch to rise in a straight line from nothing to the note over T seconds, the time must grow as t less t squared over 2T: quickly at first, while the tape is barely moving, and not at all at the end, when it is at speed. The first point is given no length, so the drawing starts at once on the second, whose formula is 1 less (1 less t) squared, the same curve turned over. The time ends held at 0.5, so the sound plays on, half a second late, at its own pitch; the run out is removed, as the end is no longer an end, and the tape level's amplitude rests at 1. The hold macro no longer has a hold to move, so it is removed.

```calmsynth
load "patches/fx/Tape Stop CL.calmsynth"
remove hold
set stop "point 1 length" 0
setting stop "point 2 formula" "1 - (1 - t) ^ 2"
remove "run out"
save "patches/fx/Tape Start CL.calmsynth"
```

### 6.3. Tape Stop Bass

One saw, an octave down, darker, and mono: the bass line that dies at the end of a phrase.

```calmsynth
load "patches/fx/Tape Stop CL.calmsynth"
remove VA1
set filter cutoff 900
mono retrigger
set "voice sum" dB 2.5
save "patches/fx/Tape Stop Bass CL.calmsynth"
```
