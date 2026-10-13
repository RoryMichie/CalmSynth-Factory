# CS-80 Swell

The Yamaha CS-80 is the sound of Vangelis's film scores: big, slow brass that swells out of nothing, bends up into its pitch, and opens as the player leans into the key. Its voices have a high pass and a low pass filter in series, and one control, brilliance, moves both at once, so the whole band of the sound lifts together rather than only its top. Its keyboard is touch sensitive, and touch goes to brilliance too: play harder and the note is brighter and thinner, not only louder. This tutorial builds that swell from a saw straight into the voice sum, around a single number that every part of the brightness follows.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1: an attack of a quarter of a second, a sustain of 0.9, and a long release of 1.2 seconds, so chords overlap as they change.

```calmsynth
new "CS-80 Swell.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.25
set "amp env" decay 1
set "amp env" sustain 0.9
set "amp env" release 1.2
```

## 2. Two saws

A second saw beside the first, the two eight cents apart, four either side of the note. The second starts half a cycle along from the first, so the two saws' jumps never fall together, which keeps the peaks of a chord down.

```calmsynth
insert saw beside VA1
set VA1 pitch -0.04
set VA2 pitch 0.04
set VA2 phase 0.5
```

## 3. Two filters in series

The CS-80's filters are 12 dB an octave each, a low pass and then a high pass. The state variable low pass, at 500 Hz with a Q of 1.2 and key tracking of 0.5, and after it the state variable high pass at 90 Hz.

```calmsynth
insert "low pass" before "voice sum" audio
rename filter1 "low pass"
set "low pass" cutoff 500
set "low pass" Q 1.2
setting "low pass" "key tracking" 0.5
insert "high pass" before "voice sum" audio
rename filter1 "high pass"
set "high pass" cutoff 90
set "high pass" Q 0.9
```

## 4. The swell

An envelope opens the low pass by up to 2500 Hz with an attack of 0.9 seconds, more than three times the amplitude's, and then settles to half of that over two seconds. So the note fades in dull, keeps opening after it has reached full level, and then relaxes: the swell of a brass section leaning into a long chord.

```calmsynth
insert envelope free
rename "free env1" "swell env"
modulate "swell env" level "low pass" cutoff 0 2500
set "swell env" attack 0.9
set "swell env" decay 2
set "swell env" sustain 0.5
set "swell env" release 1.2
```

## 5. Brilliance

A constant is a module that gives out its value, and what is modulated onto its value adds to it, so it is a place where several things can be summed and then sent on. Here it is brilliance. Its value rests at 0; the note's velocity adds 0 to 1 to it. Its output is declared from -1 to 1, so a modulation from -3000 to 3000 Hz into the low pass's cutoff passes its value on times 3000, and one from -250 to 250 Hz into the high pass's passes it on times 250. A note at full velocity lifts the low pass by 3000 Hz and the high pass by 250: brighter, and thinner at the bottom, as a CS-80 played hard is. A macro will add to brilliance too, and whatever adds to it moves both filters together.

```calmsynth
insert constant free
rename "free const1" brilliance
set brilliance value 0
modulate note velocity brilliance value 0 1
modulate brilliance out "low pass" cutoff -3000 3000
modulate brilliance out "high pass" cutoff -250 250
```

## 6. The bend into the note

The CS-80's pitch envelope can start each note below its pitch and slide it up, which is half of what makes its brass sound blown. A third envelope, with an attack of 0.18 seconds and a sustain of 1, moves both saws' pitches from 0.6 semitones flat at its rest to the note itself at its peak. The note scoops up into tune; and when the key is let go, the envelope's release lets it sag back down as it fades. The two modulations are renamed "scoop 1" and "scoop 2", so their depth can be changed later.

```calmsynth
insert envelope free
rename "free env1" "pitch env"
set "pitch env" attack 0.18
set "pitch env" sustain 1
set "pitch env" release 1.2
modulate "pitch env" level VA1 pitch -0.6 0
modulate "pitch env" level VA2 pitch -0.6 0
rename mod6 "scoop 1"
rename mod7 "scoop 2"
```

## 7. Vibrato

The CS-80 gives vibrato by pressing harder into a key that is already down. Here a sine inserted free at 5 Hz goes into a gain, and the gain into both saws' pitches by 0.3 semitones either way. The gain's amplitude rests at 1, and the macro in section 9 multiplies it from 0 to 1, so at the macro's rest there is no vibrato.

```calmsynth
insert sine free
rename "free VA1" "vibrato lfo"
set "vibrato lfo" frequency 5
insert gain free
rename "free gain1" vibrato
connect "vibrato lfo" audio vibrato audio
modulate vibrato audio VA1 pitch -0.3 0.3
modulate vibrato audio VA2 pitch -0.3 0.3
```

## 8. The hall

Vangelis's CS-80 is never dry. The lush reverb after the voice sum, mixed at 0.2, gives the swell its hall; a macro takes it further.

```calmsynth
insert "lush reverb" before master audio
rename "lush reverb1" hall
set hall mix 0.2
set "voice sum" dB -8
```

## 9. Macros

Brilliance adds up to 0.8 to the brilliance constant, lifting both filters together. Swell lengthens the amplitude's attack by up to 1.5 seconds and the filter's by up to 2, so a chord can rise out of silence. Vibrato multiplies the vibrato gain's amplitude from 0 to 1, the player pressing into the keys. Hall raises the reverb's mix by up to 0.3.

```calmsynth
insert macro free
rename "free macro1" "brilliance amount"
modulate "brilliance amount" value brilliance value 0 0.8
insert macro free
rename "free macro1" swell
setting swell macro 2
modulate swell value "amp env" attack 0 1.5
modulate swell value "swell env" attack 0 2
insert macro free
rename "free macro1" "vibrato amount"
setting "vibrato amount" macro 3
modulate "vibrato amount" value vibrato amplitude 0 1
insert macro free
rename "free macro1" "hall amount"
setting "hall amount" macro 4
modulate "hall amount" value hall mix 0 0.3
save "patches/pad/CS-80 Swell CL.calmsynth"
```

## 10. The family

Each of these starts from CS-80 Swell.

### 10.1. CS-80 Brass

With the attacks short, 30 milliseconds for the amplitude and 0.15 seconds for the filter, the swell becomes a brass section playing its chords on time, the scoop into pitch still there at each one.

```calmsynth
load "patches/pad/CS-80 Swell CL.calmsynth"
set "amp env" attack 0.03
set "swell env" attack 0.15
set "swell env" decay 0.8
set "voice sum" dB -9
save "patches/key/CS-80 Brass CL.calmsynth"
```

### 10.2. CS-80 Swell Long

With the amplitude rising over 1.5 seconds and the filter over 3, a held chord grows for several seconds before it is fully open, for under a scene rather than in front of it.

```calmsynth
load "patches/pad/CS-80 Swell CL.calmsynth"
set "amp env" attack 1.5
set "swell env" attack 3
set "amp env" release 2.5
save "patches/pad/CS-80 Swell Long CL.calmsynth"
```

### 10.3. CS-80 Swell Bend

With the scoop deepened to a whole tone below, and taking 0.4 seconds, every chord slides up into place, the sound of the CS-80's ribbon in a single gesture.

```calmsynth
load "patches/pad/CS-80 Swell CL.calmsynth"
set "scoop 1" minimum -2
set "scoop 2" minimum -2
set "pitch env" attack 0.4
set "pitch env" release 2
save "patches/pad/CS-80 Swell Bend CL.calmsynth"
```
