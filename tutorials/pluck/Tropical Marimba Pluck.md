# Tropical Marimba Pluck

The pluck of tropical house, as Kygo and Thomas Jack used it around 2014: a soft, marimba-like note, a sine with a woody knock at its front, played in syncopated patterns and repeated by a dotted-eighth echo. The idea is a short burst of frequency modulation on a sine. For a few hundredths of a second at each note a modulator four times the note's frequency spreads sidebands up the odd harmonics, the knock of a mallet on wood; then it fades and leaves a pure sine ringing away, as a struck bar's upper modes die long before its fundamental. Velocity sets how hard the mallet strikes.

## 1. The FM pair

The classic FM kit in the starting oscillator's place, operator 2 modulating operator 1. Operator 2's ratio is 4, the ratio of a marimba bar's first overtone to its fundamental; with operator 1 at the note, its sidebands fall on the 3rd, 5th, 7th and 9th harmonics. Its index rests at 0, so with nothing moving it the kit plays a pure sine.

```calmsynth
new "Tropical Marimba Pluck.calmsynth"
replace WT1 "classic fm"
set FM1 "operator 2 ratio" 4
set FM1 "operator 2 index" 0
```

## 2. The note dies away

The amplitude envelope rises at once and falls exponentially, 60 dB in 0.8 seconds, with no sustain: a note held or let go rings the same, as a bar does. The release is exponential too, 0.4 seconds.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" "decay shape" exponential
setting "amp env" "release shape" exponential
set "amp env" attack 0.001
set "amp env" decay 0.8
set "amp env" sustain 0
set "amp env" release 0.4
```

## 3. The mallet

A second envelope throws operator 2's index up to 1 radian at each note's start and lets it fall exponentially, 60 dB in 0.15 seconds. At an index of 1 the 3rd and 5th harmonics are a few dB under the fundamental; by 30 milliseconds they are 10 dB further down, and by a tenth of a second the note is all but a sine. The short, bright front is heard as the knock.

The note's velocity strikes harder: it adds up to 1.5 radians more to the envelope's maximum, so a loud note knocks brighter as well as louder; and it sets the voice sum's dB from -12 at the softest to 0 at the hardest.

```calmsynth
insert envelope free
rename "free env1" "mallet env"
setting "mallet env" "decay shape" exponential
set "mallet env" attack 0
set "mallet env" decay 0.15
set "mallet env" sustain 0
modulate "mallet env" level FM1 "operator 2 index" 0 1
rename mod2 "mallet depth"
modulate note velocity "mallet depth" maximum 0 1.5
modulate note velocity "voice sum" dB -12 0
```

## 4. Echo and room

A high pass at 150 Hz keeps the pluck out of the bass's way. The echo after the voice sum is synced, at 0.375 seconds, a dotted eighth at any tempo, each repeat 8 dB down and thinned by a low cut at 400 Hz and a high cut at 5 kHz, so it reads as the pattern's shadow; its mix is 0.15. A lush reverb at 0.12 puts it in a warm room.

```calmsynth
insert "high pass" before "voice sum" audio
rename filter1 "low cut"
set "low cut" cutoff 150
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -8
set echo1 mix 0.15
set echo1 "low cut" 400
set echo1 "high cut" 5000
insert "lush reverb" before master audio
rename "lush reverb1" reverb
set reverb mix 0.12
set "voice sum" dB 8.5
```

## 5. Macros

Knock, the main gesture, adds up to 3 radians to the mallet's depth, from a soft rubber mallet to a hard, clacking one. Length lengthens the note by up to 0.8 seconds; longer notes overlap and add up, so length also lowers the voice sum by up to 2.5 dB to keep the loudness. Space brings up the echo and the reverb and raises the voice sum to keep the loudness.

```calmsynth
insert macro free
rename "free macro1" knock
modulate knock value "mallet depth" maximum 0 3
insert macro free
rename "free macro1" length
setting length macro 2
modulate length value "amp env" decay 0 0.8
modulate length value "voice sum" dB 0 -2.5
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value echo1 mix 0 0.17
modulate space value reverb mix 0 0.18
modulate space value "voice sum" dB 0 3
save "patches/pluck/Tropical Marimba Pluck CL.calmsynth"
```

## 6. The family

Each starts from Tropical Marimba Pluck and changes a few things.

### 6.1. Tropical Steel Pluck

Operator 2 at a ratio of 3.5 instead of 4. The sidebands now fall between the harmonics, at 2.5 and 4.5 times the note, so the knock is a clang, like a steel pan's or a struck tube's, still fading to a pure sine.

```calmsynth
load "patches/pluck/Tropical Marimba Pluck CL.calmsynth"
set FM1 "operator 2 ratio" 3.5
save "patches/pluck/Tropical Steel Pluck CL.calmsynth"
```

### 6.2. Tropical Log Drum Pluck

The knock made longer, the mallet envelope falling over 0.4 seconds, and the note shorter, 0.4 seconds: the sidebands are heard as a hollow, wooden "bonk" through most of the note, a log drum more than a marimba.

```calmsynth
load "patches/pluck/Tropical Marimba Pluck CL.calmsynth"
set "mallet env" decay 0.4
set "amp env" decay 0.4
set "voice sum" dB 10
save "patches/pluck/Tropical Log Drum Pluck CL.calmsynth"
```

### 6.3. Tropical Marimba Pluck Soft

A felt mallet: the knock's depth at a third, 0.3 radians, so the sidebands barely rise over the sine, and the note ringing longer, 1.4 seconds. With the echo's mix up to 0.25, the pluck becomes a soft, rounded tone for a breakdown, its pattern carried as much by the echo as by the notes.

```calmsynth
load "patches/pluck/Tropical Marimba Pluck CL.calmsynth"
set "mallet depth" maximum 0.3
set "amp env" decay 1.4
set echo1 mix 0.25
set "voice sum" dB 7.5
save "patches/pluck/Tropical Marimba Pluck Soft CL.calmsynth"
```
