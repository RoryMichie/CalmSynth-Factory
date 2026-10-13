# Wailing Siren

An electronic siren is an oscillator whose pitch an LFO sweeps up and down: slowly for the wail, quickly for the yelp, and by a square for the two-tone of a European emergency vehicle. The idea here is the pitch LFO itself, synced so the wail moves with the music, with a second, one-shot envelope that brings the pitch up from far below at the start of each note, as a motor siren spins up.

## 1. The tone

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Make the saw a square, the hollow tone of an electronic siren, and take off its harshest top with a low pass at 3000 Hz. An envelope on the voice sum's amplitude, with an attack of 0.1 seconds, a sustain of 1, and a release of 0.6, lets the siren come in quickly and fade as the key comes up.

```calmsynth
new "Wailing Siren.calmsynth"
replace WT1 saw
setting VA1 shape square
rename VA1 horn
insert "low pass" before "voice sum" audio
rename filter1 filter
set filter cutoff 3000
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.1
set "amp env" sustain 1
set "amp env" release 0.6
```

## 2. The wail

A triangle inserted free is an LFO. Made per voice and restarted with every note, each note's wail begins in the same place. With tempo sync on and a frequency of 0.25 Hz, it is one cycle every two bars at 120 and follows the host's tempo. Into the horn's pitch from -6 to 6 semitones, it sweeps an octave, from a tritone below the note played to a tritone above. Rename the modulation "wail depth", as a macro moves it.

```calmsynth
insert triangle free
rename "free VA1" wail
voicing wail per-voice
setting wail retrigger "every note"
setting wail "tempo sync" on
set wail frequency 0.25
modulate wail audio horn pitch -6 6
rename mod2 "wail depth"
```

Tapping the horn's pitch, it rises from the note to 6 semitones above in the first second, falls to 6 below by the third, and is back at the note by the fourth.

## 3. The spin up

A one-shot envelope with no attack and an exponential decay of 1.5 seconds adds 0 to -24 semitones to the horn's pitch: the note starts two octaves down and climbs to where the wail has it, most of the climb in the first half second, the last few semitones slowly, as a rotor coming up to speed.

```calmsynth
insert envelope free
rename "free env1" "spin up"
setting "spin up" mode one-shot
setting "spin up" "decay shape" exponential
set "spin up" attack 0
set "spin up" decay 1.5
set "spin up" sustain 0
modulate "spin up" level horn pitch 0 -24
```

## 4. Space

A reverb after the voice sum, with a mix of 0.2 and a decay of 3 seconds, puts the siren in a street.

```calmsynth
insert reverb before master audio
rename reverb1 space
set space mix 0.2
set space decay 3
set "voice sum" dB -6
```

## 5. Macros

Rate adds up to 2.75 Hz to the wail, from the slow wail at 0 to a yelp of 3 Hz at the top. Depth adds up to 6 semitones each way, two octaves of sweep at the top. Distance takes the low pass down by up to 2400 Hz adds up to 0.4 to the reverb's mix, and takes 3 dB off the voice sum: the siren a few streets away.

```calmsynth
insert macro free
rename "free macro1" rate
modulate rate value wail frequency 0 2.75
insert macro free
rename "free macro1" depth
setting depth macro 2
modulate depth value "wail depth" maximum 0 6
modulate depth value "wail depth" minimum 0 -6
insert macro free
rename "free macro1" distance
setting distance macro 3
modulate distance value filter cutoff 0 -2400
modulate distance value space mix 0 0.4
modulate distance value "voice sum" dB 0 -3
save "patches/fx/Wailing Siren CL.calmsynth"
```

## 6. The family

Each of these starts from Wailing Siren and changes one thing or a few.

### 6.1. Yelp Siren

The wail at 3 Hz, and swept a fifth each way rather than a tritone: the fast warble a siren switches to at a junction.

```calmsynth
load "patches/fx/Wailing Siren CL.calmsynth"
set wail frequency 3
set "wail depth" minimum -7
set "wail depth" maximum 7
save "patches/fx/Yelp Siren CL.calmsynth"
```

### 6.2. Two Tone Siren

The LFO made a square at 0.5 Hz, a bar for each pair of tones, swinging the pitch between the note and a fourth above it, 5 semitones: the hi-lo of a European emergency vehicle. A square LFO jumps, so the horn's pitch steps rather than slides.

```calmsynth
load "patches/fx/Wailing Siren CL.calmsynth"
setting wail shape square
set wail frequency 0.5
set "wail depth" minimum 0
set "wail depth" maximum 5
save "patches/fx/Two Tone Siren CL.calmsynth"
```

### 6.3. Air Raid Siren

A saw horn, whose rotor tone is rougher, a wail so slow that one cycle takes four bars, and a spin up of 4 seconds: the air raid siren of old war films, winding up from a growl to its howl and sinking back.

```calmsynth
load "patches/fx/Wailing Siren CL.calmsynth"
setting horn shape saw
set wail frequency 0.125
set "spin up" decay 4
set space mix 0.35
set "voice sum" dB -2
save "patches/fx/Air Raid Siren CL.calmsynth"
```
