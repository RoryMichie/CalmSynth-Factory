# Overtone Singer

Tuvan throat singers sing two notes at once: a low drone, and a whistle high above it that picks out one harmonic of the drone at a time and plays a melody on them. The trick is a resonance in the mouth made so narrow, by the tongue, that it lifts a single harmonic far above its neighbours. This patch does the same with a saw for the drone, a formant filter for the mouth around it, and a band pass at a Q of 25, narrower than the spacing of the harmonics, swept slowly across them as the tongue.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude multiplies it from 0 to 1, swelling in over 0.3 seconds as a singer's breath does, holding while the key is held, and fading over 0.8 seconds.

```calmsynth
new "Overtone Singer.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.3
set "amp env" sustain 1
set "amp env" release 0.8
```

## 2. The drone

The formant filter before the voice sum's audio input, between o and u, is the dark, closed vowel under the whistle.

```calmsynth
insert formant before "voice sum" audio
rename formant1 mouth
set mouth vowel 3.5
```

## 3. The whistle

Insert a gain beside the mouth, so it goes to the voice sum too, and a band pass before the gain's audio input; connect VA1 into the band pass, so the saw reaches it straight, not through the mouth, whose upper formants are too weak to lift. At a Q of 25 the band is 1/25 of its frequency wide: at 1000 Hz, 40 Hz, where the harmonics of C3 are 131 Hz apart, so it rings on one at a time.

The band pass's key tracking at 1 multiplies its cutoff by the note's frequency over 440 Hz, so a cutoff of 3080 Hz is 7 times 440, the seventh harmonic of whatever note is played. The gain's 6 dB lift the chosen harmonic to the drone's level.

```calmsynth
insert gain beside mouth
rename gain1 "whistle level"
insert "band pass" before "whistle level" audio
rename filter1 whistle
connect VA1 audio whistle audio
setting whistle "key tracking" 1
set whistle cutoff 3080
set whistle Q 25
set "whistle level" dB 6
```

## 4. The tongue

A triangle LFO inserted free adds 0 to 3520 Hz to the cutoff, eight times 440, so the band climbs from the 7th harmonic to the 15th and back down, once every ten seconds at 0.1 Hz. As it passes each harmonic, that harmonic is lifted and the one before falls back: the whistle walks up and down the harmonic series, a natural scale, in which the 7th harmonic is a third of a semitone flat of the piano's nearest note, the 11th falls about halfway between two, and the 13th is 40 cents sharp.

```calmsynth
insert triangle free
rename "free VA1" tongue
set tongue frequency 0.1
modulate tongue audio whistle cutoff 0 3520
rename mod2 "tongue depth"
```

## 5. The room

The drone wants a room to ring in: a reverb before the master's input, at a mix of 0.15. One voice at a time is a singer, so the patch is mono, gliding over 0.2 seconds between drones played legato. The note's velocity sets the level over 9 dB, and the voice sum's 13 dB bring the narrow sound up to the library's loudness.

```calmsynth
insert reverb before master audio
set reverb1 mix 0.15
mono glide
glide time 0.2
modulate note velocity "voice sum" dB -9 0
set "voice sum" dB 13
```

## 6. Macros

Three macros: tongue, which speeds the sweep from ten seconds to under two; whistle, which lifts the chosen harmonic 6 dB more, from beside the drone to over it; and space, more reverb.

```calmsynth
insert macro free
rename "free macro1" "tongue speed"
modulate "tongue speed" value tongue frequency 0 0.5
insert macro free
rename "free macro1" "whistle amount"
setting "whistle amount" macro 2
modulate "whistle amount" value "whistle level" dB 0 6
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value reverb1 mix 0 0.3
save "patches/pad/Overtone Singer CL.calmsynth"
```

## 7. The family

Each of these starts from Overtone Singer and changes one thing.

### 7.1. Overtone Melody

The tongue sweeping is a demonstration; a singer plays tunes. Here a sample and hold, synced to a beat at 2 Hz, draws a random value each beat, and a function turns it into a harmonic: its formula, 440 times 6 plus 6 times x rounded to a whole number, is the cutoff of a harmonic from the 6th to the 12th, which the key tracking puts on whatever note is played. The cutoff's rest goes to 0, so the function's output is the whole of it, and the function declares its output as 2640 to 5280 Hz, which the modulation passes through unchanged. The tongue macro now speeds the melody, to sixteenths at the top.

```calmsynth
load "patches/pad/Overtone Singer CL.calmsynth"
remove tongue
set whistle cutoff 0
insert "sample and hold" free
rename "free S&H1" melody
setting melody "tempo sync" on
set melody frequency 2
insert function free
rename "free fn1" harmonic
setting harmonic formula "440 * round(6 + 6 * x)"
modulate melody audio harmonic x 0 1
modulate harmonic out whistle cutoff 2640 5280
modulate "tongue speed" value melody frequency 0 6
set "voice sum" dB 11.5
save "patches/pad/Overtone Melody CL.calmsynth"
```

### 7.2. Overtone Singer Low

The drone an octave down and the mouth open on a: the growling low style, kargyraa, where the whistle sits lower and the drone carries more of the sound. A low saw through an open vowel is a train of sharp pulses, its peaks far above its loudness, so a soft clipper before the voice sum's audio input, driven 15 dB, rounds them into the rasp of the style, and the voice sum comes down to match.

```calmsynth
load "patches/pad/Overtone Singer CL.calmsynth"
set VA1 pitch -12
set mouth vowel 0
insert "soft clipper" before "voice sum" audio
rename distortion1 growl
set growl drive 15
set "voice sum" dB 5
save "patches/pad/Overtone Singer Low CL.calmsynth"
```

### 7.3. Overtone Pad

Poly, with a second's swell and a long release: under a chord, one tongue sweeps every note's whistle at once, each through its own harmonic series, so the chord shimmers with harmonics rising and falling in step.

```calmsynth
load "patches/pad/Overtone Singer CL.calmsynth"
voices 16
set "amp env" attack 1
set "amp env" release 1.5
set reverb1 mix 0.25
set "voice sum" dB 6
save "patches/pad/Overtone Pad CL.calmsynth"
```
