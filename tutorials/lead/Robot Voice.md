# Robot Voice

A vocoder makes one sound speak with another's mouth. It splits the modulator, usually a voice, into bands spread evenly in octaves, follows how loud each band is, and turns the same bands of the carrier, usually a synthesizer, up and down to match. What comes out has the carrier's pitch and the modulator's vowels: the robot voices of Kraftwerk and of every talking synthesizer since.

Nothing recorded goes into this one. The voice is built in the patch: a saw at one fixed pitch, as a monotone speaker, through a formant filter whose vowel jumps at random on every eighth note, opened and closed by a jaw in time with the jumps. The keys play the carrier, so the robot babbles in whatever notes are played.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude multiplies it from 0 to 1, so each note sounds while its key is held, and ends over a tenth of a second.

```calmsynth
new "Robot Voice.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" release 0.1
```

## 2. The vocoder

Put the vocoder before the voice sum's audio input. VA1, the saw that follows the keys, goes into its carrier, so the carrier is what is played. Its sixteen bands run from 100 Hz to 8 kHz, about two fifths of an octave apart, enough for vowels to be told apart.

```calmsynth
insert vocoder before "voice sum" audio
```

## 3. The speaker

The modulator is built backwards from the vocoder. A formant filter before the vocoder's modulator input is the mouth; a saw before the mouth's audio input is the speaker's vocal cords. With key tracking at 0 the speaker ignores the keys and holds 110 Hz, a low monotone, so whatever the keys play, the voice underneath is the same flat robot.

```calmsynth
insert formant before vocoder1 modulator
rename formant1 mouth
insert saw before mouth audio
rename VA2 speaker
setting speaker "key tracking" 0
set speaker frequency 110
```

## 4. Syllables

A sample and hold inserted free draws a random value from -1 to 1 and holds it until the next. With tempo sync on, at 4 Hz it draws on every eighth note, and modulating the vowel from 0 to 4 it picks a new vowel each time, anywhere from a to u: a different syllable on every eighth.

```calmsynth
insert "sample and hold" free
rename "free S&H1" syllables
setting syllables "tempo sync" on
set syllables frequency 4
modulate syllables audio mouth vowel 0 4
```

## 5. The jaw

Vowels running into one another are a drone, not speech. Speech closes between syllables. A gain between the mouth and the vocoder, the jaw, multiplied by a sine LFO from 0 to 1 at the same 4 Hz, opens once a syllable. Its phase of 0.75 puts the sine's lowest point, the jaw shut, on the moment the sample and hold draws, so each vowel changes with the mouth closed and is heard only once it opens. The jaw's 18 dB bring the quiet output of the formant filter up to the level the vocoder wants: the vocoder's output follows the modulator's level.

```calmsynth
insert gain before vocoder1 modulator
rename gain1 jaw
set jaw dB 18
insert sine free
rename "free VA1" "jaw lfo"
setting "jaw lfo" "tempo sync" on
set "jaw lfo" frequency 4
set "jaw lfo" phase 0.75
modulate "jaw lfo" audio jaw amplitude 0 1
```

## 6. Level and room

The vowels are not equally loud: the formant filter's i rings hard on its 290 Hz formant while its u is 20 dB down above its first two, so some syllables jump out of the line. A compressor after the voice sum evens them, as one does on any vocal: above -16 dB it lets the sound rise only 1 dB for every 8, its attack of 3 ms (to fall 60 dB of the way) quick enough to catch each syllable's start, and its makeup of 4 dB brings the evened line back up. A small reverb after it gives the robot a room to talk in. The note's velocity sets each voice's level over 9 dB, and the voice sum's dB sets the patch's loudness.

```calmsynth
modulate note velocity "voice sum" dB -9 0
insert reverb before master audio
set reverb1 mix 0.12
insert compressor before reverb1 audio
set comp1 threshold -16
set comp1 ratio 8
set comp1 attack 0.003
set comp1 release 0.15
set comp1 makeup 4
set "voice sum" dB 7
```

## 7. Macros

Three macros: chatter, which speeds the syllables and the jaw together from eighths to sixteenths, so the robot talks faster and stays in step with itself; throat, which shifts the speaker's formants down by up to 7 semitones, a bigger robot; and space, more reverb.

```calmsynth
insert macro free
rename "free macro1" chatter
modulate chatter value syllables frequency 0 4
modulate chatter value "jaw lfo" frequency 0 4
insert macro free
rename "free macro1" throat
setting throat macro 2
modulate throat value mouth shift 0 -7
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value reverb1 mix 0 0.3
save "patches/lead/Robot Voice CL.calmsynth"
```

## 8. The family

Each of these starts from Robot Voice and changes one thing.

### 8.1. Robot Whisper

The speaker replaced by white noise: noise has no pitch, so the voice it gives the vocoder is a whisper, and the robot whispers its syllables in the notes played. Noise spreads its power over every band rather than piling it on the harmonics of 110 Hz, so the jaw's gain goes up 12 dB to give the vocoder as much to follow.

```calmsynth
load "patches/lead/Robot Voice CL.calmsynth"
replace speaker "white noise"
set jaw dB 30
save "patches/lead/Robot Whisper CL.calmsynth"
```

### 8.2. Robot Voice Slow

Syllables and jaw at 2 Hz, a syllable a beat: slower, more deliberate speech that a melody can be heard through.

```calmsynth
load "patches/lead/Robot Voice CL.calmsynth"
set syllables frequency 2
set "jaw lfo" frequency 2
save "patches/lead/Robot Voice Slow CL.calmsynth"
```

### 8.3. Robot Choir

The robot singing chords: an attack of half a second and a release of 1.5, so held chords swell and hang, the syllables at 1 Hz, two beats each, and more of the room. Four notes at once are louder than one, so the compressor's makeup comes down 3 dB.

```calmsynth
load "patches/lead/Robot Voice CL.calmsynth"
set "amp env" attack 0.5
set "amp env" sustain 1
set "amp env" release 1.5
set syllables frequency 1
set "jaw lfo" frequency 1
set reverb1 mix 0.25
set comp1 makeup 1
save "patches/pad/Robot Choir CL.calmsynth"
```
