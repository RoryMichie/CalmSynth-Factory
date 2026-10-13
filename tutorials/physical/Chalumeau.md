# Chalumeau

The chalumeau is the clarinet's ancestor: a single reed on a cylindrical pipe, before keys and a bell were added, which is why a clarinet's low register is still called by its name. It is exactly what a breath and a tube make when wired together, and building one shows what the instrument kit's clarinet does inside. Two ideas: the loop, in which the reed and the bore push on each other a sample at a time, and the laws over the keyboard, without which a bore that speaks in the middle of the range is silent at the top.

## 1. The loop

Replace the starting oscillator, WT1, with a breath, whose kind is reed, and put a tube between it and the voice sum. The tube's mouth is closed, as a reed closes it, so it plays a clarinet's pitch with the odd harmonics. Then wire the tube's back output, what returns from the bell to the mouth, into the reed's back input. That closes a cycle, and the patch makes the connection delayed by a sample, which the tube already allows for in its length.

```calmsynth
new "Chalumeau.calmsynth"
replace WT1 breath
rename breath1 reed
insert tube before "voice sum" audio
rename tube1 bore
connect bore back reed back
```

The reed blows at a pressure of 0.7 while the key is held. Each sample it compares what the bore sends back with what the breath pushes, and lets through a share that depends on how far open the difference holds it, nearly all when nearly shut: a valve. Played at C4 the loop settles on the note within a few cents, its third harmonic 8 dB under the first and its even harmonics 34 dB and more under: a clarinet's tone, from two modules and a wire. At C6 it does not speak at all, because the bore's settings, a bell at 1500 Hz and a decay of 0.3 seconds, are right for the middle of the range only.

## 2. Laws over the keyboard

A short bore loses its sound in fewer seconds than a long one, since each trip is shorter; held to the same decay in seconds, a high note loses too much a trip to keep the reed going. And a bell whose cutoff sits under the note lets the note itself out of the bore instead of reflecting it. So the bell rises and the decay falls with the key, as the clarinet preset's pairs do, by two functions of the key: the bell `300 * 30 ^ x`, from 300 Hz at the bottom of the keyboard to 9000 at the top, and the decay `3.6 * 0.005 ^ x`, from 3.6 seconds to 0.018. Each rests at 0 on the bore and the function's output passes through unchanged. The bell's modulation is renamed for a macro.

```calmsynth
insert function free
rename "free fn1" "bell by key"
modulate note key "bell by key" x 0 1
setting "bell by key" formula "300 * 30 ^ x"
set bore bell 0
modulate "bell by key" out bore bell 300 9000
rename mod2 "bell range"
insert function free
rename "free fn1" "decay by key"
modulate note key "decay by key" x 0 1
setting "decay by key" formula "3.6 * 0.005 ^ x"
set bore decay 0
modulate "decay by key" out bore decay 0.018 3.6
```

With them, every C from C2 to C6, and A1 below, speaks within 2 cents, and their peaks are within 2 dB of one another.

## 3. Velocity and level

The breath has no velocity of its own; a key played harder should be louder. The note's velocity modulates the voice sum's dB from -12 to 0, and the voice sum's dB rests at 18, which brings the phrase at velocity 0.8 to about -16 LUFS short-term. A room follows.

```calmsynth
modulate note velocity "voice sum" dB -12 0
set "voice sum" dB 18
insert reverb before master audio
rename reverb1 room
set room mix 0.12
set room decay 1.8
set room "pre-delay" 0.02
```

## 4. Macros

Breath adds up to 0.25 to the reed's noise. Bell lifts both ends of the bell's law, the bottom by 300 Hz and the top by 9000, so more of the upper harmonics leave the bore: a brighter, more open reed, which also loses some level as the bore holds less of its sound, so the macro lifts the voice sum 3 dB as it goes. Space opens the room, gently, as a reverb fed a held note builds up.

```calmsynth
insert macro free
rename "free macro1" breath
modulate breath value reed noise 0 0.25
insert macro free
rename "free macro1" bell
setting bell macro 2
modulate bell value "bell range" minimum 0 300
modulate bell value "bell range" maximum 0 9000
modulate bell value "voice sum" dB 0 3
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.2
modulate space value room decay 0 1.5
save "patches/physical/Chalumeau CL.calmsynth"
```

## 5. The family

### 5.1. Low Chalumeau

The bore an octave down, its laws still taken at the key played: every key from C3 to C6 speaks an octave under, in tune within 2 cents.

```calmsynth
load "patches/physical/Chalumeau CL.calmsynth"
set bore pitch -12
set "voice sum" dB 23.5
save "patches/physical/Low Chalumeau CL.calmsynth"
```

### 5.2. Pan Pipes

The breath's other kind is a jet, which blows across an edge instead of through a reed, and the tube's mouth open is a flute's bore. A jet on an open bore at these laws plays the odd harmonics strongly, hollow as pan pipes, but it settles flat, by about 9 cents at C3 and 25 at C6, because the bell's low pass in the loop delays the note's own harmonic more than those above it. A third function of the key, `0.56 * x - 0.12` semitones, raises the bore and the jet together by what each key needs, so C3 to C6 come within 4 cents. The jet's pitch input is the pitch its travel is timed to, and is kept with the bore's.

```calmsynth
load "patches/physical/Chalumeau CL.calmsynth"
setting reed kind jet
setting bore mouth open
insert function free
rename "free fn1" "tuning by key"
modulate note key "tuning by key" x 0 1
setting "tuning by key" formula "0.56 * x - 0.12"
modulate "tuning by key" out bore pitch -0.12 0.44
modulate "tuning by key" out reed pitch -0.12 0.44
set "voice sum" dB 6
save "patches/physical/Pan Pipes CL.calmsynth"
```

### 5.3. Bright Chalumeau

The bell law doubled, from 600 Hz at the bottom of the keyboard to 18000 at the top, through the bell range: more of every note's upper harmonics leave the bore, an open, brassy reed nearer a shawm than a clarinet, and quieter, as the bore holds less of its sound, so the voice sum comes up 3 dB.

```calmsynth
load "patches/physical/Chalumeau CL.calmsynth"
set "bell range" minimum 600
set "bell range" maximum 18000
set "voice sum" dB 21
save "patches/physical/Bright Chalumeau CL.calmsynth"
```
