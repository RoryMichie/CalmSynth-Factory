# Spectral Morph Bass

The spectral compressor is a compressor on each of thousands of narrow bands of a sound at once. In sidechain match, each band's threshold is lifted by how loud the same band of a second sound, the sidechain, is, and with high ratios that brings every band of the first sound to the level of the second: the first sound's own detail and phases, the second's spectrum. Its mix then does something no crossfade can. Because the matched sound keeps the dry sound's phases, mixing the two moves each band's level between them, rather than layering two sounds; and below 0 the mix takes the matched sound away from the dry one, so that at -1 only what the matching changed is left: the difference between the two sounds, band by band.

Here the first sound is a reese, two saws beating, and the second is the same saw with a resonant peak an LFO sweeps up and down, written by formula as in Climbing Peak Saw. Where the two are alike the difference is nothing; where the peak lifts the second above the first, the difference is the reese at that peak. So at a mix of -1 only a band of the reese is heard, moving with the LFO: a talking reese. One macro runs the mix from -1 to 1, through the plain reese at 0 to the reese shaped by the peak at 1.

## 1. The reese

Replace the starting saw with a wavetable oscillator, write a saw into it by formula, and make it two unison copies 0.12 semitones either side of the note: the reese's slow beating.

```calmsynth
new "Spectral Morph Bass.calmsynth"
replace VA1 wavetable
table harmonics WT1 "2 / (pi * h)" --phase 0
table rename WT1 saw
setting WT1 unison 2
set WT1 detune 0.12
```

## 2. The spectral compressor

Insert a spectral compressor before the voice sum, so the reese goes through it, and make it per voice, so each note is matched against its own sidechain. In sidechain match, its slope rests at 0, flat. Ratios of 20 each way, downward above the threshold and upward below it, with no knees and no rolloff, bring each band nearly all the way to the sidechain's level, however far apart they start. Attack and release of 20 and 50 ms let the match follow the LFO, where the rests of 1 and 2 seconds would smear it. The mix rests at -1.

```calmsynth
insert "spectral compressor" before "voice sum" audio
rename spectral1 spectral
voicing spectral per-voice
setting spectral mode "sidechain match"
set spectral "downward ratio" 20
set spectral "upward ratio" 20
set spectral "upward rolloff" 0
set spectral "downward knee" 0
set spectral "upward knee" 0
set spectral attack 0.02
set spectral release 0.05
set spectral mix -1
```

At its default window of 2048 samples each band is 23 Hz wide at 48 kHz, narrow enough to hold the harmonics of a C1 apart. The compressor is late by 2175 samples, which the host makes up.

## 3. The second sound

A wavetable oscillator inserted free is an LFO; made per voice with key tracking at 1, it plays the note. Its table is the climbing peak of Climbing Peak Saw: a saw with a peak 14 dB high, 0.35 octaves wide, on the second harmonic in frame 1 and the 64th in frame 64, normalized. A gain on its way into the sidechain sets its level against the reese's. At +6 dB the normalized table matches the saw's level away from the peak, so the two are alike everywhere but at the peak, and the difference is the peak alone.

```calmsynth
insert wavetable free
rename "free WT1" voice
voicing voice per-voice
setting voice "key tracking" 1
table harmonics voice "2 / (pi * h) * (1 + 4 * exp(0 - ((log2(h) - (1 + 5 * z)) / 0.35) ^ 2))" --phase 0 --frames 1-64
table normalize voice
table rename voice "climbing peak"
insert gain before spectral sidechain
rename gain1 "voice level"
set "voice level" dB 6
connect voice audio "voice level" audio
```

## 4. The talk

A triangle LFO, per voice and starting with each note, synced at 2 Hz, a crotchet, moves the second sound's frame from 0.1 to 0.6: the peak sweeps from about the third harmonic to the 22nd and back, and the band of the reese that survives the subtraction sweeps with it.

```calmsynth
insert triangle free
rename "free VA1" talk
voicing talk per-voice
setting talk retrigger "every note"
setting talk "edge smoothing" none
setting talk "tempo sync" on
set talk frequency 2
modulate talk audio voice frame 0.1 0.6
```

`movement --notes C2:3` measured each step of the way. With the sidechain at the same level as the saw (0 dB, so a normalized table half as loud), the mids moved 5 dB at no steady rate; at +6 dB, 31 dB at 2 Hz; at +12, where the second sound is louder than the reese everywhere and the difference is most of it, 17 dB.

## 5. Envelope, level, and sub

The subtraction takes out the reese's fundamental with everything else the two sounds share, so a sine beside it carries the bottom. A gain after the compressor sets the talking band's level against the sub, 9 dB up as the difference is quiet.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" release 0.08
insert gain before "voice sum" audio
rename gain1 "morph level"
set "morph level" dB 9
insert sine beside "morph level"
rename VA1 sub
mono retrigger
set "voice sum" dB -4
```

## 6. Macros

The first macro is the morph: it adds 0 to 2 to the mix, from -1, the talking band alone, through 0 at its middle, the plain reese, to 1, the reese brought to the second sound's spectrum, a reese with a resonance sweeping through it. The matched and plain sounds are louder than the difference, 4 to 6 dB, so the same macro lowers the morph level by 6 dB as it goes. The second is the talk's speed, from a crotchet up to a semiquaver; the third the contrast, the sidechain's level up by another 6 dB, where the difference widens from the peak to most of the second sound, with the morph level down 7 dB to hold the loudness.

```calmsynth
insert macro free
rename "free macro1" morph
modulate morph value spectral mix 0 2
rename mod3 "morph mix"
modulate morph value "morph level" dB 0 -6
rename mod3 "morph fade"
insert macro free
rename "free macro1" speed
setting speed macro 2
modulate speed value talk frequency 0 6
insert macro free
rename "free macro1" contrast
setting contrast macro 3
modulate contrast value "voice level" dB 0 6
modulate contrast value "morph level" dB 0 -7
save "patches/bass/Spectral Morph Bass CL.calmsynth"
```

## 7. The family

Each of these starts from Spectral Morph Bass and changes one thing or a few.

### 7.1. Spectral Morph Shaped

The mix at 1: the reese brought to the climbing peak's spectrum, so the reese's beating is heard through a resonance that is always on a harmonic of the note, as if a filter sweeping were tuned to the key. The morph macro runs the other way here, from the shaped reese at 0 back through the plain reese to the talking band, its level rising 6 dB to match.

```calmsynth
load "patches/bass/Spectral Morph Bass CL.calmsynth"
set spectral mix 1
set "morph level" dB 1.5
set "morph mix" maximum -2
set "morph fade" maximum 6
save "patches/bass/Spectral Morph Shaped CL.calmsynth"
```

### 7.2. Spectral Morph Grains

A window of 512 samples in place of 2048: each band is four times as wide, too wide to hold the harmonics of a bass note apart, and each window a quarter as long, so the subtraction smears neighbouring harmonics into one another and the talking band turns gritty, as the spectral gate does at short windows.

```calmsynth
load "patches/bass/Spectral Morph Bass CL.calmsynth"
setting spectral window 512
set "voice sum" dB -6
save "patches/bass/Spectral Morph Grains CL.calmsynth"
```

### 7.3. Spectral Morph Square

A square for the reese, its odd harmonics alone at 4 over pi h, twice the saw's level at each. The compressor can only change bands the reese has: an empty band is never raised. So the even harmonics stay empty, the odd ones match the second sound everywhere but at its peak, and the difference is the talking band with only its odd harmonics: hollower, a clarinet's band where the saw's was a voice's.

```calmsynth
load "patches/bass/Spectral Morph Bass CL.calmsynth"
table harmonics WT1 "if(h % 2 == 1, 4 / (pi * h), 0)" --phase 0
table rename WT1 square
set "voice sum" dB -8
save "patches/bass/Spectral Morph Square CL.calmsynth"
```
