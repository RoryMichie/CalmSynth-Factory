# Choir Pad

A choir is many voices singing one vowel, each a little off the others in pitch and timing. A synthesizer's choir is the same three things: a stack of detuned sawtooth waves for the many vocal cords, a formant filter for the one mouth shape they share, and a little breath. Here the voices are a wavetable oscillator's unison of seven saws, the mouth is the formant filter on the vowel a, for "aah", and pink noise through the same mouth is the air in the sound. The vowel is on a macro, so the choir can sing "ooh" as well.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude multiplies it from 0 to 1. A choir does not start at once: an attack of 0.6 seconds lets each chord swell in, and a release of 1.5 seconds lets it hang after the keys come up. The sustain of 1 holds it at full level while the keys are held.

```calmsynth
new "Choir Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.6
set "amp env" sustain 1
set "amp env" release 1.5
```

## 2. The singers

Replace VA1 with a wavetable oscillator and name it the singers. Its table starts as one sine; a harmonics formula of one over the harmonic's number makes it a saw, the buzz of a vocal cord. Seven unison copies, spread a fifth of a semitone at the outermost and across both sides, are seven singers slightly out of tune with one another, which is what makes a section sound like a section.

```calmsynth
replace VA1 wavetable
rename WT1 singers
table harmonics singers "1 / h"
setting singers unison 7
```

## 3. The mouth

The formant filter before the voice sum's audio input puts the vowel on the singers. It starts on the vowel a, its first formants at 650 and 1080 Hz, and a cluster near 2.7 kHz, the singer's ring that carries over an orchestra.

```calmsynth
insert formant before "voice sum" audio
rename formant1 mouth
```

## 4. Breath

Insert a gain beside the singers, so it feeds the mouth too, and pink noise before the gain's audio input. The noise goes through the same mouth as the singers, so it is breathed on the same vowel, a whisper under the singing. At -6 dB it sits about 14 dB under the voices: air, not hiss.

```calmsynth
insert gain beside singers
rename gain1 "breath level"
insert "pink noise" before "breath level" audio
rename noise1 breath
set "breath level" dB -6
```

## 5. Chest

The formant filter keeps little below its first formant, so a low chord loses its weight. Insert a second gain beside the mouth, so it goes to the voice sum, and a low pass before it, and connect the singers straight into the low pass too. At 300 Hz it passes the fundamentals of the lower notes, the chest voice the mouth would have taken away, 12 dB down so it supports the vowel without muddying it.

```calmsynth
insert gain beside mouth
rename gain1 "chest level"
insert "low pass" before "chest level" audio
rename filter1 chest
connect singers audio chest audio
set chest cutoff 300
set "chest level" dB -12
```

## 6. Vibrato

A sine inserted free is a 2 Hz LFO for every voice. At 5 Hz, moving the singers' pitch a tenth of a semitone either way, it is a gentle vibrato; spread across seven detuned copies it is heard as the section's shimmer rather than one singer's wobble.

```calmsynth
insert sine free
rename "free VA1" vibrato
set vibrato frequency 5
modulate vibrato audio singers pitch -0.1 0.1
```

## 7. The room

A choir is heard in a room. A reverb before the master's input, with a 3 second decay at a mix of 0.2, puts it in one without washing it out; the space macro below brings more. The note's velocity sets each voice's level over 9 dB, so a soft chord sings softly, and the voice sum's dB sets the patch's loudness.

```calmsynth
insert reverb before master audio
set reverb1 mix 0.2
set reverb1 decay 3
modulate note velocity "voice sum" dB -9 0
set "voice sum" dB 1.5
```

## 8. Macros

Three macros: vowel, which moves the mouth from a through e, i and o to u, so a quarter of the way is "eh" and the top "ooh"; breath, which brings the noise up by 10 dB; and space, more reverb. Each adds to what it moves. The vowel's modulation is named vowel depth, so a variation can turn it round.

```calmsynth
insert macro free
rename "free macro1" vowel
modulate vowel value mouth vowel 0 4
rename mod4 "vowel depth"
insert macro free
rename "free macro1" "breath amount"
setting "breath amount" macro 2
modulate "breath amount" value "breath level" dB 0 10
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value reverb1 mix 0 0.3
save "patches/pad/Choir Pad CL.calmsynth"
```

## 9. The family

Each of these starts from Choir Pad and changes one thing.

### 9.1. Ooh Choir

The mouth on the vowel u: the first two formants close together at 350 and 600 Hz and the upper ones 15 to 20 dB down, so the choir is round and dark, the "ooh" behind a ballad. The vowel macro is turned round and shortened, to open the mouth from u to o: "ooh" to "oh".

```calmsynth
load "patches/pad/Choir Pad CL.calmsynth"
set mouth vowel 4
set "vowel depth" maximum -1
set "voice sum" dB 3.5
save "patches/pad/Ooh Choir CL.calmsynth"
```

### 9.2. Choir Pad High

Every formant shifted up 4 semitones, as a smaller throat has them: the sopranos and altos of the choir, for chords played higher up.

```calmsynth
load "patches/pad/Choir Pad CL.calmsynth"
set mouth shift 4
save "patches/pad/Choir Pad High CL.calmsynth"
```

### 9.3. Whisper Pad

The singers taken out, so only the breath is left, brought up 15 dB: a choir whispering its vowel. A slow sine moves the vowel from a to o and back every four seconds, so the whisper turns as wind does. The chest has nothing to pass, and goes too, and the breath macro, which would only turn the whole patch up, goes with them.

```calmsynth
load "patches/pad/Choir Pad CL.calmsynth"
remove singers
remove chest
remove "breath amount"
set "breath level" dB 9
insert sine free
rename "free VA1" drift
set drift frequency 0.25
modulate drift audio mouth vowel 0 3
save "patches/pad/Whisper Pad CL.calmsynth"
```
