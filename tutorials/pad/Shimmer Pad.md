# Shimmer Pad

Shimmer is a reverb whose tail climbs: a pitch shifter an octave up sits in a feedback loop that feeds the reverb, so every pass round the loop adds the sound an octave higher, and a held chord blooms into a halo of octaves above itself. It was made famous by the Eventide H8000 and Brian Eno and Daniel Lanois's records with it, and it suits any simple sound. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. A plain, soft source

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Shimmer adds its own brightness, so the source is plain: a triangle, which has only odd harmonics falling steeply, under a slow envelope. A one-second attack and a three-second release let the chord fade in and hang.

```calmsynth
new "Shimmer Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 1
set "amp env" sustain 1
set "amp env" release 3
setting VA1 shape triangle
```

## 2. The reverb

A reverb after the voice sum, its decay long at 6 seconds and its mix modest at 0.3: on its own it is a plain hall.

```calmsynth
insert reverb before master audio
rename reverb1 "shimmer verb"
set "shimmer verb" mix 0.3
set "shimmer verb" decay 6
```

## 3. The climbing loop

The loop is three modules inserted free and wired in a ring: a delay of 0.2 seconds, a pitch shifter set an octave up and wholly wet, and a gain 6 dB down, whose output goes back into the delay. The voice sum feeds the delay too. Every 0.2 seconds what is in the loop comes round an octave higher and 6 dB quieter: the chord, then the chord an octave up, then two octaves up at half the level, and so on, fading as it climbs. Connecting the gain back into the delay closes a cycle, so the patch makes that connection delayed by a sample, which is what makes feedback possible.

```calmsynth
insert delay free
rename "free delay1" climb
set climb time 0.2
insert "pitch shifter" free
rename "free pitch shifter1" "octave up"
set "octave up" mix 1
set "octave up" shift 12
set "octave up" window 80
insert gain free
rename "free gain1" feedback
set feedback dB -6
connect "voice sum" audio climb audio
connect climb audio "octave up" audio
connect "octave up" audio feedback audio
connect feedback audio climb audio
```

A loop of a plain delay is safe where a loop round the reverb itself is not: a delay gives back exactly what it is given, so a gain under 0 dB always dies away, where a reverb's tail sums to far more than its input at its resonances and runs away at once.

A low pass in the loop, at 5000 Hz, keeps the highest octaves from piling up as a whistle: each pass is a little duller as well as higher, as a real shimmer's is.

```calmsynth
insert "low pass" before feedback audio
rename filter1 "loop tone"
set "loop tone" cutoff 5000
set "loop tone" Q 0.5
```

## 4. Into the reverb

The climbing octaves are heard only through the reverb: the pitch shifter's output goes into the reverb's input, beside the dry chord, so the octaves arrive diffused into the tail and never as a distinct echo.

```calmsynth
connect "octave up" audio "shimmer verb" audio
set "voice sum" dB -11
```

Measured on a held chord, the brightness of the tail rises from about 230 Hz as the chord starts to nearly 800 Hz seconds after the keys come up, and the bands from 1 to 16 kHz are 10 to 20 dB louder than the same reverb without the loop.

## 5. Macros

Shimmer, the main gesture, raises the loop's gain toward 0 dB, so each octave falls away more slowly and the halo grows longer and higher. Space brings in more of the reverb and lengthens it. Attack slows the fade-in. Rate lengthens the loop's delay from 0.2 to a whole second, so the octaves climb one by one, slowly enough to follow, rather than all at once.

```calmsynth
insert macro free
rename "free macro1" shimmer
modulate shimmer value feedback dB 0 4
insert macro free
rename "free macro1" space
setting space macro 2
modulate space value "shimmer verb" mix 0 0.25
modulate space value "shimmer verb" decay 0 6
modulate space value "voice sum" dB 0 -4
insert macro free
rename "free macro1" attack
setting attack macro 3
modulate attack value "amp env" attack 0 4
insert macro free
rename "free macro1" rate
setting rate macro 4
modulate rate value climb time 0 0.8
save "patches/pad/Shimmer Pad CL.calmsynth"
```

## 6. The family

Each of these starts from Shimmer Pad and changes one thing or a few.

### 6.1. Shimmer Pad Fifths

With the shifter a fifth up instead of an octave, each pass adds the chord a fifth higher: the halo stacks fifths, C, G, D, A, which is brighter and stranger, more a bloom of harmony than of brightness.

```calmsynth
load "patches/pad/Shimmer Pad CL.calmsynth"
set "octave up" shift 7
rename "octave up" "fifth up"
set "voice sum" dB -14
save "patches/pad/Shimmer Pad Fifths CL.calmsynth"
```

### 6.2. Shimmer Pad Deep

With the shifter an octave down, the loop sinks instead of climbing: the tail darkens into a rumble under the chord, an undertow rather than a halo. The loop's low pass is opened, as nothing climbs into the top.

```calmsynth
load "patches/pad/Shimmer Pad CL.calmsynth"
set "octave up" shift -12
rename "octave up" "octave down"
set "loop tone" cutoff 12000
save "patches/pad/Shimmer Pad Deep CL.calmsynth"
```

### 6.3. Shimmer Pad Saw

With a saw as the source, dulled by a low pass at 1200 Hz, the chord itself is richer and the octaves above it have more to climb from.

```calmsynth
load "patches/pad/Shimmer Pad CL.calmsynth"
setting VA1 shape saw
insert "low pass" before "voice sum" audio
rename filter1 "source tone"
set "source tone" cutoff 1200
set "voice sum" dB -12
save "patches/pad/Shimmer Pad Saw CL.calmsynth"
```
