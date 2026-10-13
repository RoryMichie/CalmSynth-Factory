# Tam-tam

The tam-tam is the orchestra's great flat gong: a plate of bronze a metre across, struck with a heavy soft beater. Its stroke is a sound in two parts. First a low, dark boom, the plate's lowest modes, all that a soft beater can reach. Then, over a second or two, a roar of shimmer rises out of it, though nothing has struck the plate again: the plate is so thin and swings so far that its modes trade energy among themselves, and the energy climbs from the low modes into the high ones, the bloom. A resonator's modes do not trade energy, so here the bloom is made the other way round: a hiss, swelling and fading under an envelope, is fed into the same plate, which rings it into its own high modes.

## 1. A soft beater on a great plate

The starting patch's oscillator, WT1, becomes a mallet, the beater, and a resonator goes after it, the plate. The plate kind's modes are spread evenly through the range, and 768 of them from 30 Hz reach past 12 kHz. A felt blow at 200 Hz, five milliseconds against the bronze, drives the plate fully only below 100 Hz: the boom.

```calmsynth
new "Tam-tam.calmsynth"
replace WT1 mallet
rename mallet1 beater
setting beater blow felt
set beater hardness 200
set beater amplitude 4
insert resonator before "voice sum" audio
rename resonator1 gong
setting gong kind plate
setting gong modes 768
setting gong "key tracking" off
set gong frequency 30
set gong decay 15
set gong "top decay" 5
set gong "strike point" 0.45
set gong "pickup point" 0.2
setting gong "level formula" "1 / sqrt(n)"
mono retrigger
```

The decay of 15 seconds and 5 at 4 kHz are a big tam-tam's. A tam-tam is one plate, so the patch is mono with retriggering.

## 2. The bloom

A white noise inserted free goes through a gain, the bloom, and a high pass at 1500 Hz into the plate's audio input, beside the beater. The noise is stereo, a different hiss on each side, so the plate rings differently on the two sides and the shimmer is wide.

```calmsynth
insert "white noise" free
rename "free noise1" shimmer
insert "high pass" free
rename "free filter1" "shimmer tone"
connect shimmer audio "shimmer tone" audio
connect "shimmer tone" audio gong audio
insert gain before "shimmer tone" audio
rename gain1 bloom
set "shimmer tone" cutoff 1500
set bloom dB 10
```

An envelope in one-shot mode shapes it: rising for 1.2 seconds, then falling 60 dB over 6 seconds, whatever the key does. It multiplies the bloom's amplitude, and so does the note's velocity, so a soft stroke blooms less, as on the real plate, where the energy that climbs is the energy the stroke put in.

```calmsynth
insert envelope free
rename "free env1" "bloom env"
setting "bloom env" mode one-shot
set "bloom env" attack 1.2
set "bloom env" sustain 0
setting "bloom env" "decay shape" exponential
set "bloom env" decay 6
modulate "bloom env" level bloom amplitude 0 1
modulate note velocity bloom amplitude 0 1
```

Measured at velocity 0.8, the stroke's brightness, as the centroid of its spectrum, is near 60 Hz for the first tenth of a second, climbs through 1 kHz at half a second to 3 kHz at one, and falls back below 1 kHz by seven seconds.

## 3. Level and a hall

```calmsynth
set "voice sum" dB 1
insert "classic reverb" before master audio
rename "classic reverb1" hall
set hall decay 2.5
set hall mix 0.1
```

## 4. Macros

Bloom turns the shimmer up by up to 8 dB, from a dark gong to a roar. Ring lengthens the plate's decays by up to 15 seconds and 5; its two modulations are renamed so the family can change how far they reach, as are the modulations by which the bloom and hall macros keep the loudness. Hall brings the hall up.

```calmsynth
insert macro free
rename "free macro1" "bloom amount"
modulate "bloom amount" value bloom dB 0 8
modulate "bloom amount" value "voice sum" dB 0 -7
rename mod4 "bloom level"
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value gong decay 0 15
rename mod4 "ring length"
modulate ring value gong "top decay" 0 5
rename mod4 "ring top"
insert macro free
rename "free macro1" "hall amount"
setting "hall amount" macro 3
modulate "hall amount" value hall mix 0 0.3
modulate "hall amount" value hall decay 0 3
modulate "hall amount" value "voice sum" dB 0 -2
rename mod6 "hall level"
save "patches/drum/Tam-tam CL.calmsynth"
```

## 5. The family

Each starts from Tam-tam.

### 5.1. Opera Gong

The small gong of Peking opera, the xiaoluo, has a domed middle and a flat rim, and when it is struck its pitch slides upward as it rings, the "jiang" that punctuates the action. A plate of 96 modes from 300 Hz, struck by a hard beater, with little bloom; an envelope in one-shot mode modulating its frequency downward by 70 Hz at the stroke and returning in a third of a second makes it start low and rise to its pitch. The ring macro reaches 3 seconds further, not 15, and the hall macro takes the dry gong down 8 dB, as its few clear tones fill a hall far more than the tam-tam's roar.

```calmsynth
load "patches/drum/Tam-tam CL.calmsynth"
setting gong modes 96
set gong frequency 300
set gong decay 2.5
set gong "top decay" 1.2
set beater hardness 2500
set beater amplitude 10
set bloom dB -10
insert envelope free
rename "free env1" slide
setting slide mode one-shot
set slide attack 0
set slide sustain 0
setting slide "decay shape" exponential
set slide decay 0.35
modulate slide level gong frequency 0 -70
set "ring length" maximum 3
set "ring top" maximum 1.5
set "hall level" maximum -8
set "bloom level" maximum -2
set "voice sum" dB 3
save "patches/drum/Opera Gong CL.calmsynth"
```

### 5.2. Gamelan Gong

The great gong of a gamelan, the gong ageng, has a raised boss in its middle that tunes it to a deep, humming note, and its makers pair its modes so closely that the note beats slowly, the ombak, the gong's breath. The formula kind places the modes in pairs, each pair 0.6 percent apart, at 1, 2.14, 3.35 times the note, and on; at 50 Hz the lowest pair beats about once in three seconds. Struck with a big padded beater, it barely blooms, and its modes are too few and too low for the hiss to ring, so the bloom macro is removed and ring becomes the first macro.

```calmsynth
load "patches/drum/Tam-tam CL.calmsynth"
setting gong kind formula
setting gong modes 16
set gong frequency 50
setting gong "ratio formula" "if(n % 2 == 1, 1, 1.006) * (floor((n - 1) / 2) + 1) ^ 1.1"
setting gong "level formula" "1 / n"
set gong decay 20
set gong "top decay" 4
set bloom dB -20
set beater amplitude 3
remove "bloom amount"
setting ring macro 1
setting "hall amount" macro 2
set "voice sum" dB 8
save "patches/drum/Gamelan Gong CL.calmsynth"
```
