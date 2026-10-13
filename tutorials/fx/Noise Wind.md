# Noise Wind

Noise is every frequency at once. A band pass filter keeps only those near its cutoff, and the narrower it is, the higher its Q, the more the noise takes on a pitch, until it whistles. Move the cutoff slowly and the whistle rises and falls the way wind does around a building: that is wind, and it is nothing more than noise, a band pass, and an LFO or two. Two LFOs at rates that do not divide into each other keep the gusts from ever quite repeating. Here it is built in CalmSynth from the starting patch.

## 1. Noise through a band pass

Replace the starting oscillator, WT1, with pink noise, and put a band pass before the voice sum. Its key tracking of 1 makes the cutoff follow the keys, so the key played sets the whistle's pitch: 700 Hz at the A above middle C, an octave lower an octave down. A Q of 5 keeps a band about a fifth of an octave wide: noisy, but with a pitch to it. Pink noise, not white, because pink noise has the same energy in every octave: a band pass whose width is a share of its cutoff then passes the same level wherever the cutoff is, so the wind does not get louder as it rises in pitch. White noise has the same energy in every hertz, and through the same band pass gains 3 dB an octave.

```calmsynth
new "Noise Wind.calmsynth"
replace WT1 "pink noise"
insert "band pass" before "voice sum" audio
rename filter1 whistle
setting whistle "key tracking" 1
set whistle cutoff 700
set whistle Q 5
```

## 2. Gusts

A sine inserted free is an LFO, the same for every voice. Slow it to 0.13 Hz, one gust every 7.7 seconds, and let it move the whistle's cutoff from 250 Hz below its rest to 450 above, and the voice sum's dB from -8 to 2: as the wind rises it gets louder and higher together, as a gust does.

```calmsynth
insert sine free
rename "free VA1" gusts
set gusts frequency 0.13
modulate gusts audio whistle cutoff -250 450
modulate gusts audio "voice sum" dB -8 2
```

## 3. Eddies

A second LFO at 0.37 Hz moves the cutoff a little more, 120 Hz either way. 0.37 and 0.13 have no small common multiple, so the two together do not repeat for a long time: measured over ten seconds at C4, the cutoff wanders from 420 to 1210 Hz with no steady rate, and the brightness over an octave.

```calmsynth
insert sine free
rename "free VA1" eddies
set eddies frequency 0.37
modulate eddies audio whistle cutoff -120 120
```

## 4. Fading in and out

An envelope on the voice sum's amplitude brings the wind up over 1.2 seconds when a key is pressed and lets it die over 2.5 seconds when it is let go. The velocity adds to the voice sum's dB, from -6 to 0. A narrow band of noise is quiet for its peaks, so the voice sum comes up 14 dB.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 1.2
set "amp env" sustain 1
set "amp env" release 2.5
modulate note velocity "voice sum" dB -6 0
set "voice sum" dB 14
```

## 5. Macros

Three macros: how much it whistles (howl, adding up to 10 to the Q, and 5 dB to the voice sum, as a narrower band passes less of the noise), how restless the wind is (storm, adding up to 0.6 Hz to the gusts' rate), and how high it blows (pitch, adding up to 1500 Hz to the cutoff, before the key tracking).

```calmsynth
insert macro free
rename "free macro1" howl
modulate howl value whistle Q 0 10
modulate howl value "voice sum" dB 0 5
insert macro free
rename "free macro1" storm
setting storm macro 2
modulate storm value gusts frequency 0 0.6
insert macro free
rename "free macro1" pitch
setting pitch macro 3
modulate pitch value whistle cutoff 0 1500
save "patches/fx/Noise Wind CL.calmsynth"
```

## 6. The family

Each of these starts from Noise Wind and changes one thing or a few.

### 6.1. Noise Wind Howl

The Q at 15 leaves a band only a few percent wide, and the wind is a whistling howl down a chimney, with a clear pitch at every key.

```calmsynth
load "patches/fx/Noise Wind CL.calmsynth"
set whistle Q 15
set "voice sum" dB 16.5
save "patches/fx/Noise Wind Howl CL.calmsynth"
```

### 6.2. Noise Surf

Brown noise, which falls 3 dB an octave faster than pink, like distant surf, through a band pass opened wide, a Q of 0.7, so the waves rush rather than whistle; the gusts slowed to one wave every ten seconds. Waves breaking on a shore.

```calmsynth
load "patches/fx/Noise Wind CL.calmsynth"
setting noise1 colour brown
set whistle Q 0.7
set gusts frequency 0.1
set whistle cutoff 500
set "voice sum" dB 4.5
save "patches/fx/Noise Surf CL.calmsynth"
```

### 6.3. Noise Wind Storm

Gusts three times as fast and the eddies faster too: a gale.

```calmsynth
load "patches/fx/Noise Wind CL.calmsynth"
set gusts frequency 0.4
set eddies frequency 1.1
save "patches/fx/Noise Wind Storm CL.calmsynth"
```
