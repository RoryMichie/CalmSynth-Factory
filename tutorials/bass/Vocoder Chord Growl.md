# Vocoder Chord Growl

A chord growl puts a growl's vowel on a whole chord, the way colour bass does: a growl mixed with chords so that it plays the harmony. A vocoder does it here; an interpolation between two spectra, as in Spectral Morph Bass, is the other common way. It splits two sounds into the same bands, follows how loud each band of the modulator is, and turns the same band of the carrier up and down to match, so the carrier, here a supersaw chord, takes on the modulator's moving spectrum while keeping its own pitches. The modulator is a single growling oscillator after the voices, at a fixed low pitch: one mouth for the whole chord. Its vowel comes from the wavetable oscillator's formant warp, swept by an LFO.

## 1. The supersaw chord

Replace the starting saw with a wavetable oscillator, write a saw into it by formula, and spread it into seven unison copies, 0.2 semitones apart at the outside, at random phases. An envelope on the voice sum's amplitude opens and closes each chord. The vocoder can only give back what the carrier has, so the carrier is as bright and dense as it can be.

```calmsynth
new "Vocoder Chord Growl.calmsynth"
replace VA1 wavetable
table harmonics WT1 "2 / (pi * h)" --phase 0
table rename WT1 saw
setting WT1 unison 7
set WT1 detune 0.2
setting WT1 "random phase" 1
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" release 0.2
```

## 2. The vocoder

Insert a vocoder before the output, after the voice sum, so the voices' sum is its carrier. 24 bands from 100 Hz to 8 kHz are about a quarter of an octave each: fine enough to draw a vowel, broad enough not to ring.

```calmsynth
insert vocoder before master audio
rename vocoder1 vocoder
setting vocoder bands 24
```

## 3. The mouth

A wavetable oscillator inserted free is global with key tracking off: one oscillator for every voice at the frequency it is given, here 110 Hz, A2. Its table is a saw, which has every harmonic for the vocoder's bands to follow. Its formant warp plays the wave faster than its phase goes, up to sixteen times, and fades each restart in from silence, so its harmonics bunch into a peak at that multiple of 110 Hz: a formant, the resonance a mouth puts on a voice. Connecting it to the vocoder's modulator, and to nothing else, makes it heard only through the chord.

```calmsynth
insert wavetable free
rename "free WT1" mouth
table harmonics mouth "2 / (pi * h)" --phase 0
table rename mouth saw
set mouth frequency 110
setting mouth "warp mode" formant
connect mouth audio vocoder modulator
```

## 4. The jaw

A sine LFO, synced at 2 Hz, a crotchet, sweeps the formant warp from 0.55 to 0.95: the multiple runs from about 1.3 to 11, so the formant moves from about 150 Hz up to about 1.2 kHz and back, "oh" to "eh". The LFO is global, like the mouth, and free running, so the growl keeps time across chord changes rather than restarting with each. Choosing the formant warp set the warp's rest to 0.5, where it leaves the wave as it is; the rest goes back to 0, so the LFO's 0.55 to 0.95 is the whole of it.

```calmsynth
insert sine free
rename "free VA1" jaw
setting jaw "tempo sync" on
set jaw frequency 2
modulate jaw audio mouth warp 0.55 0.95
set mouth warp 0
```

`movement` of a held C minor triad, with the whole patch built, reads the brightness moving 2.2 octaves at 2 Hz, from about 430 Hz to 2 kHz, the low mids 16 dB and the mids 10 dB at the same rate.

## 5. The OTT

The vocoder hands back only the carrier's bands the mouth is loud in, so the chord comes out about 9 dB down, measured on a held triad, and its loudness swings with the vowel. A multiband compressor after it, begun as OTT and at a depth of 0.6, evens the swing, and its output gain brings the patch up to level.

```calmsynth
insert multiband before master audio
rename multiband1 OTT
set OTT depth 0.6
set OTT "output gain" 5.5
```

## 6. Macros

Three macros: how fast the jaw moves (speed, from a crotchet at 2 Hz to 8 Hz), how high the mouth sits (mouth, its frequency up 110 Hz to an octave higher, which moves every formant up an octave: a smaller mouth, a brighter vowel), and how long each band takes to let go (smear, the vocoder's release up from 0.1 to 0.5 seconds, blurring the vowel into a pad).

```calmsynth
insert macro free
rename "free macro1" speed
modulate speed value jaw frequency 0 6
insert macro free
rename "free macro1" "mouth size"
setting "mouth size" macro 2
modulate "mouth size" value mouth frequency 0 110
insert macro free
rename "free macro1" smear
setting smear macro 3
modulate smear value vocoder release 0 0.4
save "patches/bass/Vocoder Chord Growl CL.calmsynth"
```

## 7. The family

Each of these starts from Vocoder Chord Growl and changes one thing or a few.

### 7.1. Vocoder Chord Growl Glass

64 bands, about a tenth of an octave each: each band rings for longer and the vowel is drawn more sharply, so the chord whistles where the formant passes.

```calmsynth
load "patches/bass/Vocoder Chord Growl CL.calmsynth"
setting vocoder bands 64
set OTT "output gain" 7
save "patches/bass/Vocoder Chord Growl Glass CL.calmsynth"
```

### 7.2. Vocoder Chord Growl Hollow

The mouth a square, its odd harmonics alone: its spectrum is half as dense, so in the low bands, where each holds a harmonic or none, every other one the saw lit stays dark, and the chord comes through hollow, more a clarinet's mouth than a singer's.

```calmsynth
load "patches/bass/Vocoder Chord Growl CL.calmsynth"
table harmonics mouth "if(h % 2 == 1, 4 / (pi * h), 0)" --phase 0
table rename mouth square
set OTT "output gain" 2
save "patches/bass/Vocoder Chord Growl Hollow CL.calmsynth"
```

### 7.3. Vocoder Chord Growl Half Bar

The jaw at 1 Hz, a minim, synced: one slow "oh-eh" across two beats, the long vowel under a drop's first chords.

```calmsynth
load "patches/bass/Vocoder Chord Growl CL.calmsynth"
set jaw frequency 1
save "patches/bass/Vocoder Chord Growl Half Bar CL.calmsynth"
```
