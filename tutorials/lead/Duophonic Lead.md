# Duophonic Lead

The ARP Odyssey can play two notes at once, but it has only one filter. Hold one key and play a melody above it, and both notes go through the same filter, which its envelope throws open every time a new key goes down: the held note brightens with each note of the melody, as if the two were one instrument. That is the idea here, a filter shared by the voices rather than one for each, along with the Odyssey's ring modulator, which multiplies its two oscillators together. This tutorial builds it from a saw straight into the voice sum.

## 1. Two voices

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The patch plays two notes at a time, as the Odyssey does. With a third key, the oldest note gives way.

```calmsynth
new "Duophonic Lead.calmsynth"
replace WT1 saw
voices 2
```

## 2. The amplitude envelope

An envelope on the voice sum's amplitude, which rests at 0.25 and is multiplied from 0 to 1, per voice as an envelope is when made, so each note starts and stops on its own: a sustain of 0.9 and a release of 0.12 seconds.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" decay 0.3
set "amp env" sustain 0.9
set "amp env" release 0.12
```

## 3. The oscillators, and the ring modulator

A gain before the voice sum's audio input, renamed "ring", carries VA1, the saw. A square inserted beside the gain goes to the voice sum on its own, five cents sharp of the saw, so the two beat slowly.

```calmsynth
insert gain before "voice sum" audio
rename gain1 ring
insert square beside ring
set VA2 pitch 0.05
```

The Odyssey's ring modulator multiplies its two oscillators, and makes a sound of neither's pitch: the sums and differences of their harmonics, a hollow, clangorous tone. Here the square modulates the ring gain's amplitude, which multiplies the saw. As set, its minimum and maximum are both 1, so the saw is multiplied by 1 whatever the square does and the ring is silent; a macro will open it in section 6. The modulation is renamed "ring depth".

```calmsynth
modulate VA2 audio ring amplitude 1 1
rename mod2 "ring depth"
```

## 4. The shared filter

The filter goes after the voice sum, before the master output, so it is one filter for all voices together: the Odyssey's 24 dB low pass, its cutoff at 900 Hz and a Q of 3, enough resonance to sing as the envelope sweeps it.

```calmsynth
insert "ladder low pass 24 dB" before master audio
rename ladder1 filter
set filter cutoff 900
set filter Q 3
```

The filter's envelope must be shared too. An envelope set global hears every key: its gate is open while any key is held, and it starts again at every new note. It opens the filter by up to 3500 Hz and falls exponentially, 60 dB in 0.9 seconds, to a sustain of 0.2. So every note played re-opens the filter for both notes sounding, the held one included.

```calmsynth
insert envelope free
rename "free env1" "filter env"
voicing "filter env" global
modulate "filter env" level filter cutoff 0 3500
setting "filter env" "decay shape" exponential
set "filter env" decay 0.9
set "filter env" sustain 0.2
```

## 5. An echo, and loudness

An echo after the filter, low in the mix, and the voice sum brought down to the library's loudness.

```calmsynth
insert echo before master audio
rename echo1 echo
set echo mix 0.12
set echo feedback -8
set echo "high cut" 4000
set "voice sum" dB -9
```

## 6. Macros

Cutoff opens the shared filter by up to 4000 Hz. Resonance raises its Q by up to 5, towards a whistle, and takes the voice sum down 3 dB as it does. Ring takes the ring depth's minimum down by up to 2: half way, the square swings the saw's level between nothing and full, which is amplitude modulation, a buzz at the square's rate; at the top it swings it between full and full turned over, which is ring modulation, and the saw's own pitch is gone. Echo raises the echo's mix by up to 0.35.

```calmsynth
insert macro free
rename "free macro1" cutoff
modulate cutoff value filter cutoff 0 4000
insert macro free
rename "free macro1" resonance
setting resonance macro 2
modulate resonance value filter Q 0 5
modulate resonance value "voice sum" dB 0 -3
insert macro free
rename "free macro1" "ring amount"
setting "ring amount" macro 3
modulate "ring amount" value "ring depth" minimum 0 -2
insert macro free
rename "free macro1" "echo amount"
setting "echo amount" macro 4
modulate "echo amount" value echo mix 0 0.35
save "patches/lead/Duophonic Lead CL.calmsynth"
```

## 7. The family

Each of these starts from Duophonic Lead.

### 7.1. Duophonic Ring

With the ring depth's minimum at -1, the ring modulator is fully in, and with the square a fifth up, its sums and differences are at the note, its octave, and a twelfth and more: bell-like when the two are in tune, and sour as they drift. The ring adds its products to both oscillators, so the voice sum comes down 1 dB.

```calmsynth
load "patches/lead/Duophonic Lead CL.calmsynth"
set "ring depth" minimum -1
set VA2 pitch 7.05
set "voice sum" dB -10
save "patches/lead/Duophonic Ring CL.calmsynth"
```

### 7.2. Duophonic Pluck

With the filter's envelope falling to nothing and a sustain of 0 on the amplitude, every note is a pluck, and a held bass note under a melody plucks again with every note above it.

```calmsynth
load "patches/lead/Duophonic Lead CL.calmsynth"
set "filter env" sustain 0
set "amp env" sustain 0
set "amp env" decay 0.9
set "voice sum" dB -7.5
save "patches/lead/Duophonic Pluck CL.calmsynth"
```

### 7.3. Duophonic Squeal

With the Q at 8 and the cutoff at 500 Hz, the shared filter whistles at the top of every sweep: the Odyssey's squeal, as heard in a great many funk leads.

```calmsynth
load "patches/lead/Duophonic Lead CL.calmsynth"
set filter Q 8
set filter cutoff 500
set "voice sum" dB -11
save "patches/lead/Duophonic Squeal CL.calmsynth"
```
