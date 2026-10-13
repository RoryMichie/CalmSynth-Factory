# Random Harmonic Bleeps

The sample and hold on a resonant filter is the oldest generative sound in synthesis: a random voltage, stepped at a clock's rate, moving the cutoff of a filter close to whistling, so that a held note chatters in bleeps of different colour. Its trouble is that the whistle lands anywhere, between the notes. Here the random value goes through a map first, which puts the cutoff only ever on a harmonic of the note played, so the bleeps pick out the note's own overtones and are always in tune with it: a random melody played on one held note's harmonic series, as a jaw harp or an overtone singer plays it.

## 1. The filter that follows the key

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A state-variable low pass with a key tracking of 1 has its cutoff set for the A at 440 Hz and multiplied by the note's frequency over 440. So a cutoff of 440 times a number is that harmonic of whatever note is played: 3080 Hz is the seventh harmonic of A, and of C3 it is 916 Hz, the seventh of C3. The cutoff rests at 0, as everything is to come from the map. A Q of 12 makes the filter ring at its cutoff, a narrow peak that sings the harmonic it sits on.

```calmsynth
new "Random Harmonic Bleeps.calmsynth"
replace WT1 saw
insert "low pass" before "voice sum" audio
rename filter1 filter
setting filter "key tracking" 1
set filter cutoff 0
set filter Q 12
```

## 2. The random harmonic

A sample and hold draws a random value from -1 to 1 at every sixteenth: 8 Hz, tempo synced, restarting with the note. A map turns it into a harmonic: its twelve entries take ins evenly from -1 to 1 and give out 440 times the harmonics 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, and 16. With lookup nearest, each draw lands on one of them, each as likely as the next. The odd harmonics above 9 are left out, as the 11th and 13th fall between the notes of a scale and sound out of tune against the rest. The map's output declares its lowest and highest outs, so modulating the cutoff from 880 to 7040 passes them through unchanged. The modulation is renamed harmonic range, as a variation below changes its ends.

```calmsynth
insert "sample and hold" free
rename "free S&H1" random
set random frequency 8
setting random "tempo sync" on
setting random retrigger "every note"
insert map free
rename "free map1" harmonics
connect random audio harmonics in
setting harmonics entries 12
set harmonics "entry 1 in" -1.0
set harmonics "entry 1 out" 880
set harmonics "entry 2 in" -0.818182
set harmonics "entry 2 out" 1320
set harmonics "entry 3 in" -0.636364
set harmonics "entry 3 out" 1760
set harmonics "entry 4 in" -0.454545
set harmonics "entry 4 out" 2200
set harmonics "entry 5 in" -0.272727
set harmonics "entry 5 out" 2640
set harmonics "entry 6 in" -0.090909
set harmonics "entry 6 out" 3080
set harmonics "entry 7 in" 0.090909
set harmonics "entry 7 out" 3520
set harmonics "entry 8 in" 0.272727
set harmonics "entry 8 out" 3960
set harmonics "entry 9 in" 0.454545
set harmonics "entry 9 out" 4400
set harmonics "entry 10 in" 0.636364
set harmonics "entry 10 out" 5280
set harmonics "entry 11 in" 0.818182
set harmonics "entry 11 out" 6160
set harmonics "entry 12 in" 1.0
set harmonics "entry 12 out" 7040
modulate harmonics out filter cutoff 880 7040
rename mod1 "harmonic range"
```

## 3. A bleep at every step

A square clock at the same 8 Hz, restarting with the note, gates the amplitude envelope, so each step of the sample and hold is a note of its own, falling fast and released in 30 ms halfway through the step. The two restart together and tick together, so each bleep has one harmonic.

```calmsynth
insert square free
rename "free VA1" clock
set clock frequency 8
setting clock "tempo sync" on
setting clock retrigger "every note"
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
connect clock audio "amp env" gate
set "amp env" attack 0.001
setting "amp env" "decay shape" exponential
set "amp env" decay 0.4
set "amp env" sustain 0
set "amp env" release 0.03
```

## 4. Taming the ring

A resonant filter whose cutoff jumps rings hardest at the jump: the peaks are 14 dB above the sound's loudness. A soft clipper after the filter, at its 6 dB of drive, rounds those peaks off as an overdriven analogue filter's output stage did, which brings the peaks to 6 dB above the loudness and gives the ring a little grit. An echo of a dotted eighth spreads the bleeps across the stereo field.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 clipper
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -8
set echo1 mix 0.15
set echo1 cross 0.6
set echo1 "high cut" 6000
set "voice sum" dB 1.5
```

## 5. Macros

Resonance sharpens the ring towards a whistle. Length lets each bleep ring on into the next. Drive pushes the clipper harder. Echo raises the echo's mix and feedback.

```calmsynth
insert macro free
rename "free macro1" resonance
modulate resonance value filter Q 0 12
insert macro free
rename "free macro1" length
setting length macro 2
modulate length value "amp env" decay 0 1.5
modulate length value "amp env" release 0 0.2
insert macro free
rename "free macro1" drive
setting drive macro 3
modulate drive value clipper drive 0 12
insert macro free
rename "free macro1" echo
setting echo macro 4
modulate echo value echo1 mix 0 0.3
modulate echo value echo1 feedback 0 4
save "patches/fx/Random Harmonic Bleeps CL.calmsynth"
```

## 6. The family

### 6.1. Random Harmonic Bleeps Odd

Only the odd harmonics, 3 to 15, seven entries from -1 to 1. The map now declares 1320 to 6600 Hz as its lowest and highest, so the harmonic range's minimum and maximum are set to those, to pass them through unchanged. A clarinet's harmonics: hollower, and the 11th and 13th, which are kept out of the main patch, give it a modal, slightly foreign colour.

```calmsynth
load "patches/fx/Random Harmonic Bleeps CL.calmsynth"
setting harmonics entries 7
set harmonics "entry 1 in" -1.0
set harmonics "entry 1 out" 1320
set harmonics "entry 2 in" -0.666667
set harmonics "entry 2 out" 2200
set harmonics "entry 3 in" -0.333333
set harmonics "entry 3 out" 3080
set harmonics "entry 4 in" 0.0
set harmonics "entry 4 out" 3960
set harmonics "entry 5 in" 0.333333
set harmonics "entry 5 out" 4840
set harmonics "entry 6 in" 0.666667
set harmonics "entry 6 out" 5720
set harmonics "entry 7 in" 1.0
set harmonics "entry 7 out" 6600
set "harmonic range" minimum 1320
set "harmonic range" maximum 6600
save "patches/fx/Random Harmonic Bleeps Odd CL.calmsynth"
```

### 6.2. Random Harmonic Bleeps Band

The filter's response is band pass: the saw's body is taken away and only the ringing harmonic is left, a whistle stepping about the overtone series. A band pass passes one harmonic of the saw, which is far quieter than the whole, so the clipper's drive comes up to 24 dB to meet it, and the whistle is pushed into the clipper's curve, where it gains odd harmonics of its own.

```calmsynth
load "patches/fx/Random Harmonic Bleeps CL.calmsynth"
setting filter response "band pass"
set clipper drive 24
set "voice sum" dB 4
save "patches/fx/Random Harmonic Bleeps Band CL.calmsynth"
```

### 6.3. Random Harmonic Bleeps Eighths

The clock and the sample and hold at 4 Hz, eighths, and a longer decay: fewer bleeps, each ringing, and the echo on a dotted quarter.

```calmsynth
load "patches/fx/Random Harmonic Bleeps CL.calmsynth"
set clock frequency 4
set random frequency 4
set "amp env" decay 1
set echo1 time 0.75
save "patches/fx/Random Harmonic Bleeps Eighths CL.calmsynth"
```
