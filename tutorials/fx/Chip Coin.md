# Chip Coin

A game's sound effects on a chip are its music channels playing a pitch that moves by rule: a coin is two notes a fourth apart, the second ringing out; a jump is a pulse sweeping up; a power-up a staircase of notes climbing; a fall a long slide down. Every one is a drawing of pitch against time, and an MSEG is exactly that: points, each a level and a length, played once. Here the NES pulse plays the coin, and its family the rest, each a different drawing.

## 1. The pulse

The NES's 50 percent pulse, the square, as in NES Pulse Lead, sections 1 and 2. Its pitch is raised 23 semitones, so that C4 plays the coin at B5, where the famous one is; every other key plays it higher or lower.

```calmsynth
new "Chip Coin.calmsynth"
replace VA1 wavetable
rename WT1 pulse
table wave pulse "if(x < 0.5 / 2 ^ (frame - 1), 1, -1) - (1 / 2 ^ (frame - 1) - 1)" --frames 1-3
table rename pulse "NES pulses"
setting pulse quality aliased
setting pulse interpolation "instant step"
set pulse pitch 23
```

## 2. The drawing

The MSEG is inserted free, made per voice, and set to play once from its first point at every note: mode oneshot, retrigger every note. Its range, 0 to 1, makes a modulation from it run from its minimum at a level of 0. Three points draw the coin. Point 1 stays at 0 for 0.07 seconds, the first note. Point 2 is also at 0 with a length of 0, a jump. Point 3 is at 1, where a oneshot stays. So the level is 0 for 70 milliseconds and then 1 for good.

```calmsynth
insert mseg free
rename "free MSEG1" drawing
voicing drawing per-voice
setting drawing mode oneshot
setting drawing retrigger "every note"
setting drawing range "0 to 1"
setting drawing points 3
set drawing "point 1 start" 0
set drawing "point 1 length" 0.07
set drawing "point 2 start" 0
set drawing "point 2 length" 0
set drawing "point 3 start" 1
modulate drawing audio pulse pitch 0 5
rename mod1 "sweep range"
```

The modulation, renamed "sweep range", adds 0 to 5 semitones to the pitch: B5, then E6, a fourth higher. Changing its maximum changes the interval, and changing the drawing changes the gesture; the family does both.

## 3. The ring

The amplitude envelope is one-shot, so the sound plays out whatever the key does: an instant attack and an exponential decay of 0.9 seconds to nothing, so the second note rings and dies away.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" mode one-shot
set "amp env" attack 0
setting "amp env" "decay shape" exponential
set "amp env" decay 0.9
set "amp env" sustain 0
set "amp env" release 0.01
set "voice sum" dB 2
```

## 4. Macros

The first macro, "stretch", slows the drawing: the MSEG's speed multiplies, so the macro takes it from 1 down to 0.4, and the coin's first note lasts from 70 to 175 milliseconds. The second, "reach", raises the end of the sweep by up to 7 semitones: the coin's second note from a fourth up to an octave above the first, and in the family, a jump that leaps higher or a fall that stops short. The third, "echo", adds a dotted-eighth echo.

```calmsynth
insert macro free
rename "free macro1" stretch
modulate stretch value drawing speed 1 0.4
insert macro free
rename "free macro1" reach
setting reach macro 2
modulate reach value "sweep range" maximum 0 7
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -9
set echo1 mix 0
insert macro free
rename "free macro1" echo
setting echo macro 3
modulate echo value echo1 mix 0 0.4
save "patches/fx/Chip Coin CL.calmsynth"
```

## 5. The family

Each redraws the MSEG and sets the sweep range.

### 5.1. Chip Jump

One segment, from 0 to 1 over 0.25 seconds on a fast-start curve, so most of the rise is at the beginning, mapped onto 12 semitones: the pulse leaps up an octave and settles. The base pitch is lower, so C4 jumps from C5. The decay is shorter, a hop and not a ring.

```calmsynth
load "patches/fx/Chip Coin CL.calmsynth"
setting drawing points 2
set drawing "point 1 start" 0
set drawing "point 1 length" 0.25
setting drawing "point 1 curve" "fast start"
set drawing "point 2 start" 1
set "sweep range" maximum 12
set pulse pitch 12
set "amp env" decay 0.45
set "voice sum" dB 6
save "patches/fx/Chip Jump CL.calmsynth"
```

### 5.2. Chip Power Up

A staircase: one segment from 0 to 1 over 0.6 seconds, on the steps curve with 12 steps, mapped onto two octaves, so the pulse climbs in twelve notes each two semitones above the last, a whole-tone run upward. The decay is long enough to carry the run.

```calmsynth
load "patches/fx/Chip Coin CL.calmsynth"
setting drawing points 2
set drawing "point 1 start" 0
set drawing "point 1 length" 0.6
setting drawing "point 1 curve" steps
setting drawing "point 1 steps" 12
set drawing "point 2 start" 1
set "sweep range" maximum 24
set pulse pitch 0
set "amp env" decay 1.5
set "voice sum" dB 4.5
save "patches/fx/Chip Power Up CL.calmsynth"
```

### 5.3. Chip Fall

The same rise drawn over a second and mapped downwards, from 0 to -36 semitones: the sweep range's maximum below its minimum turns any drawing upside down. On a slow start and end curve, the fall begins and ends gently, the sound of a character falling off the screen.

```calmsynth
load "patches/fx/Chip Coin CL.calmsynth"
setting drawing points 2
set drawing "point 1 start" 0
set drawing "point 1 length" 1
setting drawing "point 1 curve" "slow start/end"
set drawing "point 2 start" 1
set "sweep range" maximum -36
set pulse pitch 24
set "amp env" decay 1.6
set "voice sum" dB 3
save "patches/fx/Chip Fall CL.calmsynth"
```
