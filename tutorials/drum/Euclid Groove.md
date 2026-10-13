# Euclid Groove

In 2005 Godfried Toussaint noticed that a great many of the world's rhythms are the same thing: some number of hits spread as evenly as they can be over some number of steps. Three hits over eight steps, as evenly as eight allows, is x..x..x., the Cuban tresillo and the heart of reggaeton; five over eight is the cinquillo; four over seven is a Balkan rhythm in seven. He called them Euclidean rhythms, after the algorithm that finds them. Hold one key, and this patch plays three of them at once: a kick on three over eight, a tuned percussion on four over seven, and hats on every sixteenth with some left out at random. The seven against the eight is a polymeter: the two only line up again every fifty-six sixteenths, three and a half bars.

## 1. The clock

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A square LFO at 8 Hz, tempo synced, ticks sixteenths, restarting with the note so the first falls with the key.

```calmsynth
new "Euclid Groove.calmsynth"
replace WT1 saw
insert square free
rename "free VA1" clock
set clock frequency 8
setting clock "tempo sync" on
setting clock retrigger "every note"
```

## 2. The kick's rhythm, by formula

A counter of eight counts the sixteenths; its step output is 0 at the first and 1 at the eighth, in sevenths, and the key's gate resets it so each note starts the bar afresh. A function turns the step into a hit or a rest. Its formula first brings the step back to a whole number, k = round(x * 7), from 0 to 7. Then, for p hits over n steps, step k is a hit where

```text
hit(k) = floor(k * p / n) - floor((k - 1) * p / n)
```

which is 1 where k * p / n has just passed a whole number and 0 elsewhere: the hits spread as evenly as whole steps allow, which is the Euclidean rhythm. With p = 3 and n = 8 it gives 1, 0, 0, 1, 0, 0, 1, 0. The function holds its output for the whole step, so two hits in a row would run together; an and of the function and the clock opens only for the first half of each step that is a hit, which gives every hit an opening of its own.

```calmsynth
insert counter free
rename "free counter1" "kick steps"
setting "kick steps" count 8
connect clock audio "kick steps" trigger
connect note gate "kick steps" reset
insert function free
rename "free fn1" "kick pattern"
setting "kick pattern" formula "floor(round(x * 7) * 3 / 8) - floor((round(x * 7) - 1) * 3 / 8)"
connect "kick steps" step "kick pattern" x
insert and free
rename "free logic1" "kick gate"
connect "kick pattern" out "kick gate" a
connect clock audio "kick gate" b
```

## 3. The kick

The starting saw becomes a sine at 48 Hz, with key tracking off so the kick's pitch stays where it is whatever key is held, and a gain after it for its envelope. Both the kick's envelopes are one-shot: the gate starts them and they run their course however short it is. The amplitude falls 60 dB in 0.6 seconds; the pitch envelope adds 160 Hz to the sine's frequency at the hit and takes it away within 0.15 seconds, the falling pitch that makes a sine into a kick.

```calmsynth
setting VA1 shape sine
rename VA1 kick
setting kick "key tracking" 0
set kick frequency 48
insert gain before "voice sum" audio
rename gain1 "kick level"
insert envelope free
rename "free env1" "kick env"
connect "kick gate" out "kick env" gate
setting "kick env" mode one-shot
setting "kick env" "decay shape" exponential
set "kick env" attack 0.001
set "kick env" decay 0.6
set "kick env" sustain 0
modulate "kick env" level "kick level" amplitude 0 1
insert envelope free
rename "free env1" "kick pitch env"
connect "kick gate" out "kick pitch env" gate
setting "kick pitch env" mode one-shot
setting "kick pitch env" "decay shape" exponential
set "kick pitch env" attack 0.001
set "kick pitch env" decay 0.15
set "kick pitch env" sustain 0
modulate "kick pitch env" level kick frequency 0 160
rename mod2 "kick sweep"
```

## 4. Four over seven

A second counter, of seven, on the same clock, and a second function with p = 4 and n = 7, k = round(x * 6): 1, 0, 1, 0, 1, 0, 1. Its last hit and its first fall on neighbouring sixteenths, the limp that makes rhythms in seven dance. The percussion is a sine that follows the key, so the held key tunes it, through a gain of its own; a one-shot envelope rings it for 0.3 seconds and bends its pitch down 5 semitones as it falls, the slap of a hand drum's skin. It sits 3 dB under the kick.

The gain is made free and connected to the voice sum first, so that the sine inserted before its audio input goes only into it.

```calmsynth
insert counter free
rename "free counter1" "perc steps"
setting "perc steps" count 7
connect clock audio "perc steps" trigger
connect note gate "perc steps" reset
insert function free
rename "free fn1" "perc pattern"
setting "perc pattern" formula "floor(round(x * 6) * 4 / 7) - floor((round(x * 6) - 1) * 4 / 7)"
connect "perc steps" step "perc pattern" x
insert and free
rename "free logic1" "perc gate"
connect "perc pattern" out "perc gate" a
connect clock audio "perc gate" b
insert gain free
rename "free gain1" "perc level"
connect "perc level" audio "voice sum" audio
set "perc level" dB -3
insert sine before "perc level" audio
rename VA1 perc
insert envelope free
rename "free env1" "perc env"
connect "perc gate" out "perc env" gate
setting "perc env" mode one-shot
setting "perc env" "decay shape" exponential
set "perc env" attack 0.001
set "perc env" decay 0.3
set "perc env" sustain 0
modulate "perc env" level "perc level" amplitude 0 1
modulate "perc env" level perc pitch 0 5
```

## 5. Hats by chance

A probability gate on the clock sends each sixteenth to its output a three times in four, at random, and to b otherwise. The hat is white noise through a high pass at 8 kHz, with a one-shot envelope gated by a, falling 60 dB in 60 ms, 4 dB down on the kick. Its random choices come from a stream seeded the same way every time, so a render from the start is the same each time it is made; within one performance the stream runs on, and each held note leaves out different hats.

```calmsynth
insert "probability gate" free
rename "free chance1" "hat chance"
connect clock audio "hat chance" trigger
set "hat chance" probability 0.75
insert gain free
rename "free gain1" "hat level"
connect "hat level" audio "voice sum" audio
insert "white noise" before "hat level" audio
insert "high pass" before "hat level" audio
rename filter1 "hat filter"
set "hat filter" cutoff 8000
insert envelope free
rename "free env1" "hat env"
connect "hat chance" a "hat env" gate
setting "hat env" mode one-shot
setting "hat env" "decay shape" exponential
set "hat env" attack 0.001
set "hat env" decay 0.06
set "hat env" sustain 0
modulate "hat env" level "hat level" amplitude 0 1
set "hat level" dB -4
```

## 6. Glue and room

Where the kick and the percussion hit together, at the first step of each, their peaks add. A soft clipper before the voice sum takes all three layers, and at a drive of 0 dB rounds those coincident peaks a little, as a drum bus's saturation does. A reverb, at a mix of 0.08, puts the kit in a small room. The voice sum's dB sets the loudness.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 glue
set glue drive 0
insert reverb before master audio
set reverb1 mix 0.08
set reverb1 decay 0.8
set "voice sum" dB 5.5
```

## 7. Macros

Hats raises the hats' probability to 1, every sixteenth. Punch deepens the kick's pitch sweep. Ring lengthens the percussion's decay. Room raises the reverb's mix, and the voice sum by 2 dB with it, as the reverb's mix takes the dry sound down as it brings the wet up.

```calmsynth
insert macro free
rename "free macro1" hats
modulate hats value "hat chance" probability 0 0.25
insert macro free
rename "free macro1" punch
setting punch macro 2
modulate punch value "kick sweep" maximum 0 200
insert macro free
rename "free macro1" ring
setting ring macro 3
modulate ring value "perc env" decay 0 0.9
insert macro free
rename "free macro1" room
setting room macro 4
modulate room value reverb1 mix 0 0.3
modulate room value "voice sum" dB 0 2
save "patches/drum/Euclid Groove CL.calmsynth"
```

## 8. The family

### 8.1. Euclid Groove Cinquillo

The kick on five over eight, x.xx.xx.: the cinquillo of Cuban danzón, busier, and with the percussion's seven against it, restless.

```calmsynth
load "patches/drum/Euclid Groove CL.calmsynth"
setting "kick pattern" formula "floor(round(x * 7) * 5 / 8) - floor((round(x * 7) - 1) * 5 / 8)"
save "patches/drum/Euclid Groove Cinquillo CL.calmsynth"
```

### 8.2. Euclid Groove Five

The percussion's counter counts five and its formula spreads three hits over them, x.x.x, the shape of a bar of five. Five against eight comes round every forty sixteenths, two and a half bars.

```calmsynth
load "patches/drum/Euclid Groove CL.calmsynth"
setting "perc steps" count 5
setting "perc pattern" formula "floor(round(x * 4) * 3 / 5) - floor((round(x * 4) - 1) * 3 / 5)"
save "patches/drum/Euclid Groove Five CL.calmsynth"
```

### 8.3. Euclid Groove Turned

A Euclidean rhythm can be turned, started from a different step, and is a different groove. Adding 2 to k in the kick's formula starts the tresillo from its third step: .x..x.x., which puts the kick off the downbeat and lets the percussion's first hit lead.

```calmsynth
load "patches/drum/Euclid Groove CL.calmsynth"
setting "kick pattern" formula "floor((round(x * 7) + 2) * 3 / 8) - floor((round(x * 7) + 1) * 3 / 8)"
save "patches/drum/Euclid Groove Turned CL.calmsynth"
```
