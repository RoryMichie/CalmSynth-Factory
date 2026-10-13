# Talking Bass

A talking bass is a bright bass note pushed through the resonances of a mouth, with something moving the mouth from vowel to vowel in time with the music, so the bass says "yoi" or "wow" on every beat. The mouth is the formant filter: five band passes at a vowel's formants, the resonances a vocal tract puts on the buzz of the vocal cords, with a vowel input that glides from a through e, i and o to u. Here a pair of detuned saws give it a dense buzz to shape, a soft clipper after it turns the vowel into a growl, and a sine underneath carries the weight the formants take away.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude multiplies it from 0 to 1, so the note sounds while the key is held. A sustain of 1 keeps the note at full level; the talking comes from the mouth, not the envelope. The short release ends each note cleanly.

```calmsynth
new "Talking Bass.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" sustain 1
set "amp env" release 0.08
```

## 2. The mouth

Put the formant filter before the voice sum's audio input, so the saw goes through it, and name it the mouth. Insert a second saw beside VA1, so it feeds the mouth too, and pitch the two a tenth of a semitone either side of the note. Their slow beating fills the gaps between the harmonics of a low note, so the narrow bands of the mouth always find something to ring on.

```calmsynth
insert formant before "voice sum" audio
rename formant1 mouth
insert saw beside VA1
set VA1 pitch 0.1
set VA2 pitch -0.1
```

The formant filter keeps only what lies near the formants, from 290 Hz up, so a bass note through it is quiet and has lost its fundamental. The next two steps deal with each.

## 3. The growl

A soft clipper after the mouth, named the clipper and driven 18 dB, brings the quiet vowel up to full level and squashes it into a growl: the clipping adds harmonics above each formant, so the vowel comes through as a rasp rather than a whistle. The note's velocity adds up to 8 dB more drive, so a harder note growls more.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 clipper
set clipper drive 18
modulate note velocity clipper drive 0 8
```

## 4. The sub

The fundamental comes back as a sine of its own. Insert a gain beside the clipper, so it goes to the voice sum too, and a sine before the gain's audio input, so the sine goes through the gain. The gain at -9 dB sets the sine under the talking: there to be felt, not so loud that it covers the vowel.

```calmsynth
insert gain beside clipper
rename gain1 "sub level"
insert sine before "sub level" audio
rename VA3 sub
set "sub level" dB -9
```

## 5. The talking

A sine inserted free is an LFO. Made per voice and retriggered on every note, it starts each note at the same place in its cycle, so every note speaks alike. With tempo sync on, 2 Hz is one cycle a beat. It adds 2 to 4 to the vowel, which rests at 0: from i through o to u and back, "you-ee, you-ee", the vowels a talking bass is known by.

```calmsynth
insert sine free
rename "free VA1" "talk lfo"
voicing "talk lfo" per-voice
setting "talk lfo" retrigger "every note"
setting "talk lfo" "tempo sync" on
set "talk lfo" frequency 2
modulate "talk lfo" audio mouth vowel 2 4
rename mod3 "talk depth"
```

The sine starts at the middle of its swing, so each note opens on o, rises to u, and swings down to i halfway through the beat.

## 6. Playing it as a bass

One note at a time, each restarting the talking. The voice sum's dB sets the patch's loudness for browsing.

```calmsynth
mono retrigger
set "voice sum" dB -4
```

## 7. Macros

Three macros: talk, which speeds the LFO from a beat up to a sixteenth; growl, more drive; and throat, which shifts every formant down by up to 7 semitones, a bigger mouth and a darker vowel. Each adds to what it moves, so at 0 the patch is as built above.

```calmsynth
insert macro free
rename "free macro1" talk
modulate talk value "talk lfo" frequency 0 6
insert macro free
rename "free macro1" growl
setting growl macro 2
modulate growl value clipper drive 0 12
insert macro free
rename "free macro1" throat
setting throat macro 3
modulate throat value mouth shift 0 -7
save "patches/bass/Talking Bass CL.calmsynth"
```

## 8. The family

Each of these starts from Talking Bass and changes one thing.

### 8.1. Yoi Bass

An envelope in place of the LFO: each note says its vowel once, from u down to i over a fifth of a second, and holds the i. The envelope adds 0 to 2 to a vowel resting at 2, so it starts at u and falls back to i as it decays. With the LFO gone the talk macro has nothing to move, so it is replaced by one named yoi, which lengthens the word from a fifth of a second to most of one.

```calmsynth
load "patches/bass/Talking Bass CL.calmsynth"
remove "talk lfo"
remove talk
set mouth vowel 2
insert envelope free
rename "free env1" "yoi env"
modulate "yoi env" level mouth vowel 0 2
set "yoi env" decay 0.2
set "yoi env" sustain 0
insert macro free
rename "free macro1" yoi
modulate yoi value "yoi env" decay 0 0.6
save "patches/bass/Yoi Bass CL.calmsynth"
```

### 8.2. Talking Bass Eighths

The LFO at 4 Hz, two words a beat: the busier pattern of a drum and bass line.

```calmsynth
load "patches/bass/Talking Bass CL.calmsynth"
set "talk lfo" frequency 4
save "patches/bass/Talking Bass Eighths CL.calmsynth"
```

### 8.3. Talking Bass Wide

The LFO swings the whole way, from a to u and back, every vowel the mouth has, at half the rate: "wah-ee-oo", slower and more open.

```calmsynth
load "patches/bass/Talking Bass CL.calmsynth"
set "talk depth" minimum 0
set "talk lfo" frequency 1
save "patches/bass/Talking Bass Wide CL.calmsynth"
```

### 8.4. Talking Bass Square

Squares in place of the saws have only odd harmonics, so the mouth finds every other band empty and the vowel turns hollow and nasal.

```calmsynth
load "patches/bass/Talking Bass CL.calmsynth"
setting VA1 shape square
setting VA2 shape square
save "patches/bass/Talking Bass Square CL.calmsynth"
```
