# 808 Closed Hat

The TR-808 makes its hi-hats and cymbal from six square-wave oscillators sounding at once, at 205.3, 304.4, 369.6, 522.7, 540, and 800 Hz. None of these is a whole multiple of another, so their harmonics land everywhere above 2 kHz in a thicket that is not quite noise: it has a metallic grain that noise does not, because it is made of steady tones. Filters take only the top of that thicket, and a short envelope makes it a tick. That is the idea: a cloud of unrelated tones, heard only at the top. Here it is built from the starting patch, and set against recordings of the machine.

## 1. Six oscillators

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The starting patch's saw becomes the first square. Each one after it is inserted beside the first, so that all six go into whatever comes next, and renamed as it is made; with key tracking at 0 each plays its own frequency whatever key is played.

```calmsynth
new "808 Closed Hat.calmsynth"
replace WT1 saw
rename VA1 osc1
setting osc1 shape square
setting osc1 "key tracking" 0
set osc1 frequency 205.3
insert square beside osc1
rename VA1 osc2
setting osc2 "key tracking" 0
set osc2 frequency 304.4
insert square beside osc1
rename VA1 osc3
setting osc3 "key tracking" 0
set osc3 frequency 369.6
insert square beside osc1
rename VA1 osc4
setting osc4 "key tracking" 0
set osc4 frequency 522.7
insert square beside osc1
rename VA1 osc5
setting osc5 "key tracking" 0
set osc5 frequency 540
insert square beside osc1
rename VA1 osc6
setting osc6 "key tracking" 0
set osc6 frequency 800
setting osc1 retrigger "free running"
setting osc2 retrigger "free running"
setting osc3 retrigger "free running"
setting osc4 retrigger "free running"
setting osc5 retrigger "free running"
setting osc6 retrigger "free running"
mono retrigger
```

On their own the six are a harsh organ chord: the fundamentals and the low harmonics are tones the ear can follow. The hat is in what comes above them. In the 808 the six run all the time and each hit opens a gate onto them, so no two hits catch them at the same point. Free running, they are never set back to the start of their cycle, and mono keeps the one voice, so the oscillators run on from hit to hit as the machine's do.

## 2. Taking the top

A band pass at 6.6 kHz picks out the region where the recording is loudest, and two high passes after it, at 3.4 and 10 kHz, cut what lies below so steeply that the chord underneath is gone. In the recording everything under 2 kHz is at least 34 dB under the loudest band, at 8 kHz. These three were fitted to the recording together with the envelope below; the fit preferred the second high pass at 10 kHz, which with the band pass's gentle slope makes a broad hump at 8 kHz.

```calmsynth
insert "band pass" before "voice sum" audio
rename filter1 band
set band cutoff 6600
set band Q 0.9
insert "high pass" before "voice sum" audio
rename filter1 "high pass 1"
set "high pass 1" cutoff 3400
insert "high pass" before "voice sum" audio
rename filter1 "high pass 2"
set "high pass 2" cutoff 10000
insert disperser before "voice sum" audio
setting disperser1 stages 16
set disperser1 frequency 7000
```

A square's jump, with everything under it filtered away, is a spike, and six squares make a crackle of spikes whose peaks stand 26 dB over their average, where the recording's stand 13. The 808's filters are analog and smear each jump a little in time. A disperser does the same: 16 allpass stages at 7 kHz delay the frequencies around 7 kHz by different amounts, so each spike is drawn out into a short chirp. Every frequency keeps its level, so the spectrum is as it was, but the peaks come down 8 dB.

## 3. The envelope

The recording holds near its peak for 20 milliseconds and is 8 dB down by 50. An envelope's timed decay, 0.088 seconds long, with its halfway at 0.41, falls along a curve from full to nothing in that time, nearer a straight line than an exponential, which holds the tick for a moment and then shuts it. It plays one-shot, so the key's length does not matter.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0
set "amp env" sustain 0
set "amp env" decay 0.088
set "amp env" "decay halfway" 0.41
setting "amp env" mode one-shot
modulate note velocity "voice sum" dB -12 0
```

The note's velocity goes into the voice sum's dB, from -12 dB at the softest, so a pattern of hats can be accented.

## 4. Room under the peak

Even smeared, the hat's peaks stand well over its loudness. A soft clipper after the voice sum, with no drive of its own, rounds off what comes near full scale and leaves the rest; the voice sum's dB is how hard the hat is pushed into it, and a gain after it at -6 dB keeps the output's peaks under -3 dB, the clipper's own smoothing letting a bright peak through up to 3 dB over its ceiling. Pushed this hard, the hat measures 4.0 dB apart from the recording on average, against 3.5 unclipped: the price of sitting as loud as the kick in a pattern.

```calmsynth
insert "soft clipper" before master audio
rename distortion1 limit
set limit drive 0
insert gain before master audio
rename gain1 output
set output dB -6
set "voice sum" dB 26
```

## 5. Macros

Three macros: decay (macro 1), from closed towards open, taking the voice sum down 7 dB as the longer hat fills the gaps between hits; tone, the band and the first high pass moved up together for a thinner, finer hat; and metal, all six oscillators raised together by half again, which keeps the cloud's shape and moves its grain.

```calmsynth
insert macro free
rename "free macro1" decay
modulate decay value "amp env" decay 0 0.4
modulate decay value "voice sum" dB 0 -7
rename mod4 "decay trim"
insert macro free
rename "free macro1" tone
setting tone macro 2
modulate tone value band cutoff 0 4000
modulate tone value "high pass 1" cutoff 0 3000
insert macro free
rename "free macro1" metal
setting metal macro 3
modulate metal value osc1 frequency 0 102.65
modulate metal value osc2 frequency 0 152.2
modulate metal value osc3 frequency 0 184.8
modulate metal value osc4 frequency 0 261.35
modulate metal value osc5 frequency 0 270
modulate metal value osc6 frequency 0 400
save "patches/drum/808 Closed Hat CL.calmsynth"
```

## 6. The family

Each of these starts from 808 Closed Hat and changes a few things.

### 6.1. 808 Open Hat

The same six oscillators and filters, with the envelope's decay lengthened to 0.65 seconds: the hat rings on. Fitted to a recording of the 808's open hat, the decay's halfway stays near where the closed hat's is, so the open hat is the closed one let go for longer. Its decay macro has less of a gap to fill, so it takes only 2 dB off.

```calmsynth
load "patches/drum/808 Closed Hat CL.calmsynth"
set "amp env" decay 0.65
set "amp env" "decay halfway" 0.39
set "voice sum" dB 18
set "decay trim" maximum -2
save "patches/drum/808 Open Hat CL.calmsynth"
```

### 6.2. 606 Closed Hat

The TR-606 makes its hats from six oscillators too, and its closed hat is the 808's with a different fall: exponential, quickest at the strike and trailing after, where the 808's holds and then shuts. The envelope's decay is made exponential, 60 dB in 0.1 seconds, and the band pass is raised to 7 kHz. The shorter hat has to be pushed harder into the soft clipper to be as loud, and pushed this hard, the filters that bring the oversampled clipper back to the host's rate ring past its ceiling, so its oversampling is turned off, which holds the peaks where they should be, and the gain after it can then be raised to -4.5 dB. Against the 606's recording the heard difference is 3.8 dB on average.

```calmsynth
load "patches/drum/808 Closed Hat CL.calmsynth"
setting "amp env" "decay shape" exponential
set "amp env" decay 0.1
set band cutoff 7000
setting limit oversampling none
set output dB -4.5
set "voice sum" dB 30
save "patches/drum/606 Closed Hat CL.calmsynth"
```

### 6.3. 606 Open Hat

The 606's open hat rings far longer than the 808's, 23 dB down only after a second: the 808 Open Hat's decay lengthened to 1.2 seconds with its halfway at 0.4. Fitted to the 606's recording, the heard difference is 5.9 dB on average.

```calmsynth
load "patches/drum/808 Open Hat CL.calmsynth"
set "amp env" decay 1.2
set "amp env" "decay halfway" 0.4
set "voice sum" dB 16
save "patches/drum/606 Open Hat CL.calmsynth"
```

