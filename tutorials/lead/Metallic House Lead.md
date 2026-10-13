# Metallic House Lead

The lead of future house, as Oliver Heldens and Tchami made it around 2014: a short, metallic tone, driven hard, then squeezed through a band pass so that only a narrow, vocal band of it is left. Two ideas make it. Frequency modulation at a ratio of 3, its index thrown high at each note's start and falling, gives the metal and the pluck. Distortion followed by a band pass at a fixed frequency turns the result into something like a vowel: whatever note is played, the band stays where it is, as a formant does in a voice.

## 1. The FM pair

The classic FM kit, in the starting oscillator's place, starts as two operators: operator 2 modulating operator 1, which is heard. Operator 2 at a ratio of 3 puts its sidebands at the note plus and minus whole multiples of three times its frequency, all on harmonics of the note, but skipping about the series so that the tone is hollow and bright, like struck metal tubing. An index of 1.5 radians is where it rests; a little feedback on operator 1, 0.2, roughens the carrier towards a saw.

```calmsynth
new "Metallic House Lead.calmsynth"
replace WT1 "classic fm"
set FM1 "operator 2 ratio" 3
set FM1 "operator 2 index" 1.5
set FM1 "operator 1 feedback" 0.2
```

## 2. The metal envelope and the amplitude

An envelope adds up to 4 radians to operator 2's index at each note's start and falls exponentially, 60 dB in 0.4 seconds. The FM spectrum widens with the index, so each note starts with a clang of high sidebands that settles to the resting tone in a tenth of a second or so: that is the pluck. The amplitude envelope falls from full to a sustain of 0.5 over a quarter of a second, so held notes stay but the front of each is louder.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.002
set "amp env" decay 0.25
set "amp env" sustain 0.5
set "amp env" release 0.1
insert envelope free
rename "free env1" "metal env"
setting "metal env" "decay shape" exponential
set "metal env" attack 0.001
set "metal env" decay 0.4
set "metal env" sustain 0
modulate "metal env" level FM1 "operator 2 index" 0 4
rename mod2 "metal depth"
```

## 3. Drive, then the band

A soft clipper driven 14 dB flattens the FM tone's tops, which fills in the harmonics the ratio of 3 skipped and evens out the level between notes. Then a band pass at 1800 Hz with a Q of 1.4 keeps only the band around it. The band does not follow the keyboard: every note passes through the same narrow window, so low notes are heard by their upper harmonics and high notes by their lower, and the line has one fixed "vowel" running through it. That is the future house sound, more than the oscillator is.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 drive
set drive drive 14
insert "band pass" before "voice sum" audio
rename filter1 band
set band cutoff 1800
set band Q 1.4
```

## 4. Voice and space

Mono with a glide of 40 milliseconds, as the lead lines of the style slide between their notes, and a lush reverb at a mix of 0.1.

```calmsynth
mono glide
glide time 0.04
insert "lush reverb" before master audio
rename "lush reverb1" reverb
set reverb mix 0.1
set "voice sum" dB 2
```

## 5. Macros

Formant, the main gesture, moves the band up by as much as 2500 Hz, from a dark "oh" to a bright, nasal "ee". Metal opens the metal envelope by up to 6 radians more, a harder clang at each note. Focus raises the band's Q by up to 3, narrowing the window to a whistling, more vocal band; a narrower band passes less, so focus also raises the voice sum by up to 4 dB. Space adds to the reverb's mix and raises the voice sum to keep the loudness.

```calmsynth
insert macro free
rename "free macro1" formant
modulate formant value band cutoff 0 2500
insert macro free
rename "free macro1" metal
setting metal macro 2
modulate metal value "metal depth" maximum 0 6
insert macro free
rename "free macro1" focus
setting focus macro 3
modulate focus value band Q 0 3
modulate focus value "voice sum" dB 0 4
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb mix 0 0.25
modulate space value "voice sum" dB 0 2.5
save "patches/lead/Metallic House Lead CL.calmsynth"
```

## 6. The family

Each starts from Metallic House Lead and changes a few things.

### 6.1. Metallic House Wobble

A sine LFO with tempo sync on, at 4 Hz, which at 120 beats a minute, where 2 Hz is a crotchet, is an eighth note, and so at any tempo: it swings the band 700 Hz either side of its rest twice a beat, the bouncing "wow-wow" of the style's drops.

```calmsynth
load "patches/lead/Metallic House Lead CL.calmsynth"
insert sine free
rename "free VA1" wobble
setting wobble "tempo sync" on
set wobble frequency 4
modulate wobble audio band cutoff -700 700
setting wobble retrigger "every note"
set "voice sum" dB 1.5
save "patches/lead/Metallic House Wobble CL.calmsynth"
```

The LFO starts afresh at every note, so the wobble falls in the same place in every note however the notes are placed.

### 6.2. Metallic House Pluck

No sustain on the amplitude, each note falling away in 0.3 seconds: the lead as a pluck for offbeat chords and short riffs. It is poly again, with eight voices, so chords can be played.

```calmsynth
load "patches/lead/Metallic House Lead CL.calmsynth"
set "amp env" sustain 0
set "amp env" decay 0.3
voices 8
set "voice sum" dB 2
save "patches/pluck/Metallic House Pluck CL.calmsynth"
```

### 6.3. Metallic House Bass

The band down at 700 Hz, where it catches the second to tenth harmonics of a bass note, and a sine under it for the floor the band pass takes away: a wavetable oscillator beside the band, so it goes straight to the voice sum, its table one harmonic at 0.2 of full scale. The same metal-and-formant sound as the bassline under a future house drop, where the bass and the lead are often the one patch.

```calmsynth
load "patches/lead/Metallic House Lead CL.calmsynth"
set band cutoff 700
insert wavetable beside band
table harmonics WT1 "if(h == 1, 0.2, 0)"
table rename WT1 sub
set "voice sum" dB 4.5
save "patches/bass/Metallic House Bass CL.calmsynth"
```
