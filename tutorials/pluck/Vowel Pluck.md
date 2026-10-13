# Vowel Pluck

A pluck whose filter does not just close but speaks: each note says "yah". The formant filter's vowel input glides from a through e, i and o to u, so an envelope on it moves the mouth once a note. Falling from i to a, the first formant opens from 290 to 650 Hz and the second falls from 1870 to 1080, which is the y-glide of "yah". Played fast, a line of these sounds like a scat singer made of synthesizer.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude multiplies it from 0 to 1, with a decay of half a second to nothing: a pluck. The release of 0.3 seconds lets a note let go early still ring out briefly.

```calmsynth
new "Vowel Pluck.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" decay 0.5
set "amp env" sustain 0
set "amp env" release 0.3
```

## 2. The mouth

The formant filter before the voice sum's audio input, so the saw speaks through it. Resting on the vowel a, it is an open "aah".

```calmsynth
insert formant before "voice sum" audio
rename formant1 mouth
```

## 3. The word

A second envelope adds to the vowel. At the start of each note it adds 1, taking the mouth to e, and it falls back to a. Its decay is exponential, so most of the glide is over in the first tenth of a second, and its 0.25 seconds are the time to fall 60 dB: a quick "yah" rather than a slow "ee-yaah". The note's velocity adds up to 1.25 more, so a note at 0.8 starts from i, a full "yah", and a soft one from nearer e, a smaller "eh-ah".

```calmsynth
insert envelope free
rename "free env1" "vowel env"
modulate "vowel env" level mouth vowel 0 1
rename mod2 "word depth"
modulate note velocity "word depth" maximum 0 1.25
rename mod2 "word velocity"
setting "vowel env" "decay shape" exponential
set "vowel env" decay 0.25
set "vowel env" sustain 0
```

## 4. Level and echo

The formant filter passes only what lies near its formants, and how loud that is depends on which harmonics of the note land on them, so some notes and vowels come out several dB over others. A soft clipper after it, at its starting drive of 6 dB, rounds off the loudest of them, and the voice sum's 7 dB bring the pluck up to the level of the rest of the library. A tempo-synced echo, its 0.375 seconds a dotted eighth, at a mix of 0.15 and each repeat 8 dB down, puts a little space behind the line.

```calmsynth
insert "soft clipper" before "voice sum" audio
set "voice sum" dB 7
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 feedback -8
set echo1 mix 0.15
```

## 5. Macros

Three macros: word, which stretches the vowel envelope from a quarter of a second to three quarters, a slower "yaah"; throat, which shifts every formant down by up to 7 semitones, a bigger mouth; and echo, more of the echo.

```calmsynth
insert macro free
rename "free macro1" word
modulate word value "vowel env" decay 0 0.5
insert macro free
rename "free macro1" throat
setting throat macro 2
modulate throat value mouth shift 0 -7
insert macro free
rename "free macro1" "echo amount"
setting "echo amount" macro 3
modulate "echo amount" value echo1 mix 0 0.35
save "patches/pluck/Vowel Pluck CL.calmsynth"
```

## 6. The family

Each of these starts from Vowel Pluck and changes one thing.

### 6.1. Vowel Pluck Oh

The mouth resting on u and the envelope taking it the other way, to o and back, the velocity now setting how far it goes downward: each note opens on "oh" and closes to "ooh", a rounder, darker word.

```calmsynth
load "patches/pluck/Vowel Pluck CL.calmsynth"
set mouth vowel 4
set "word depth" maximum 0
set "word velocity" maximum -1.25
set "voice sum" dB 7.5
save "patches/pluck/Vowel Pluck Oh CL.calmsynth"
```

### 6.2. Vowel Pluck Square

A square in place of the saw has only odd harmonics, so half the formants' bands find nothing to ring on, and the word comes out hollow and nasal, like a toy speaking.

```calmsynth
load "patches/pluck/Vowel Pluck CL.calmsynth"
setting VA1 shape square
set "voice sum" dB 5.5
save "patches/pluck/Vowel Pluck Square CL.calmsynth"
```

### 6.3. Vowel Keys

A decay of a second and a half on the amplitude and the word over a whole second: each chord says its "yah" slowly and rings, a vowel instrument for keys parts.

```calmsynth
load "patches/pluck/Vowel Pluck CL.calmsynth"
set "amp env" decay 1.5
set "amp env" release 0.6
set "vowel env" decay 1
set "voice sum" dB 3.5
save "patches/key/Vowel Keys CL.calmsynth"
```
