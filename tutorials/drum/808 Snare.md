# 808 Snare

The TR-808's snare is two halves mixed: a drum and its wires. The drum is two bridged-T resonances, the same circuit as the 808's kick tuned higher, struck by one trigger pulse; the wires are white noise through a filter, with an envelope of their own. The snappy knob sets how much of the wires there is, and the tone knob tilts the balance between the two resonances. That is the whole idea, a pitched thud and a burst of hiss struck together, and it is the pattern of nearly every synthesised snare since. Here each half is built from the starting patch and set against recordings of the machine.

## 1. Two resonances

As in the 808 Kick tutorial, the starting patch's oscillator becomes a mallet, the trigger pulse, and a resonator with a single mode is a bridged-T. Read from the recordings, the 808 snare's two resonances are at 179.7 and 331.7 Hz, the higher a little under a ninth above the lower, and they never move: every snare in the collection has them there, whatever its tone and snappy. With key tracking off each rings at its own frequency whatever key is played.

```calmsynth
new "808 Snare.calmsynth"
replace WT1 mallet
rename mallet1 pulse
insert resonator before "voice sum" audio
rename resonator1 "low head"
setting "low head" kind formula
setting "low head" modes 1
setting "low head" "key tracking" off
set "low head" frequency 179.7
set "low head" decay 0.19
insert resonator beside "low head"
rename resonator1 "high head"
connect pulse audio "high head" audio
setting "high head" kind formula
setting "high head" modes 1
setting "high head" "key tracking" off
set "high head" frequency 331.7
set "high head" decay 0.06
setting "high head" "level formula" "0.8"
mono retrigger
```

The second resonator is inserted beside the first, which sends it to the voice sum too, and then the pulse is connected into it. The lower rings for 0.19 seconds to fall 60 dB and the higher for only 0.06: in the recordings the higher is a bright knock at the very start and is 34 dB under the lower by 50 milliseconds. A resonator's level formula multiplies how hard each mode is driven; with one mode, a plain number is its level, here 0.8.

## 2. The wires

White noise through a band pass at 3.4 kHz with a Q of 0.95 is the wires: a broad hump from 1.5 to 8 kHz, as the recordings have it, where a high pass alone left too much hiss at the very top. A gain after it, its amplitude multiplied by an envelope falling 60 dB in 0.21 seconds, makes the burst.

```calmsynth
insert "white noise" free
rename "free noise1" noise
insert "band pass" free
rename "free filter1" "wire filter"
set "wire filter" cutoff 3400
set "wire filter" Q 0.95
insert gain free
rename "free gain1" snappy
set snappy dB -1.9
connect noise audio "wire filter" audio
connect "wire filter" audio snappy audio
connect snappy audio "voice sum" audio
insert envelope free
rename "free env1" "snappy env"
modulate "snappy env" level snappy amplitude 0 1
set "snappy env" attack 0
set "snappy env" sustain 0
setting "snappy env" "decay shape" exponential
set "snappy env" decay 0.21
setting "snappy env" mode one-shot
modulate note velocity snappy dB -12 0
```

The wires' level, their filter, and the two envelopes' times were fitted together to a recording of the machine, which brought the heard difference to 3.0 dB on average. The mallet strikes the drum more softly for a softer note of itself; the note's velocity goes into the wires' dB as well, from -12 dB at the softest, so a ghost note is a quieter, darker snare and not just a quieter one.

## 3. Room under the peak

A snare's crack comes and goes in a few milliseconds, so its peaks stand far over its loudness. As in the 808 Cowbell, a soft clipper after the voice sum, with no drive of its own, rounds off only what comes near full scale, and a gain after it, at -6.5 dB, keeps the output's peaks under -3 dB. The clipper is oversampled, and the filters that bring its sound back down to the host's rate ring a little after a clipped peak, so the gain leaves 3.5 dB of room above the clipper's ceiling rather than none. The voice sum's dB is how hard the snare is pushed into it, and sets its loudness. Pushed this far, the crack is squashed a little: the heard difference to the recording goes from 3.0 dB to 4.1, the price of sitting as loud as the kick.

```calmsynth
insert "soft clipper" before master audio
rename distortion1 limit
set limit drive 0
insert gain before master audio
rename gain1 output
set output dB -6.5
set "voice sum" dB 28
```

## 4. Macros

Four macros: snappy (macro 1), the 808's own snappy knob, more of the wires, with the voice sum taken down 5 dB as they come up; tone, the wires' band raised, for a brighter, thinner rattle; decay, the drum and the wires both ringing longer; each takes the voice sum down a little as it goes, so the snare stays as loud; and tune, both resonances raised together by up to half again, keeping their interval.

```calmsynth
insert macro free
rename "free macro1" "snappy amount"
modulate "snappy amount" value snappy dB 0 9
modulate "snappy amount" value "voice sum" dB 0 -5
insert macro free
rename "free macro1" tone
setting tone macro 2
modulate tone value "wire filter" cutoff 0 2500
modulate tone value "voice sum" dB 0 -2.5
insert macro free
rename "free macro1" decay
setting decay macro 3
modulate decay value "snappy env" decay 0 0.5
modulate decay value "low head" decay 0 0.25
modulate decay value "voice sum" dB 0 -3
insert macro free
rename "free macro1" tune
setting tune macro 4
modulate tune value "low head" frequency 0 90
modulate tune value "high head" frequency 0 166
save "patches/drum/808 Snare CL.calmsynth"
```

## 5. The family

Each of these starts from 808 Snare and changes a few things.

### 5.1. 808 Snare Knock

The tone knob the other way: the higher resonance as loud as the lower and ringing nearly as long, so the drum knocks rather than thuds, and the wires a little quieter beneath it.

```calmsynth
load "patches/drum/808 Snare CL.calmsynth"
setting "high head" "level formula" "1.6"
set "high head" decay 0.15
set snappy dB -5
set "voice sum" dB 29
save "patches/drum/808 Snare Knock CL.calmsynth"
```

### 5.2. 808 Snare Snappy

The snappy knob turned up and the wires held longer: a hissing snare whose drum is underneath.

```calmsynth
load "patches/drum/808 Snare CL.calmsynth"
set snappy dB 6
set "snappy env" decay 0.35
set "voice sum" dB 19
save "patches/drum/808 Snare Snappy CL.calmsynth"
```
