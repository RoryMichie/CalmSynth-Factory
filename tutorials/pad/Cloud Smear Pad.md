# Cloud Smear Pad

Mutable Instruments' Clouds is a texture synthesizer: it records what comes into it and plays it back as grains, with its own diffuser, reverb and feedback after them, so an ordinary chord comes out smeared in time, wide, and grainy, a pad made of the memory of the chord rather than the chord. CalmSynth has Clouds whole, as Surge XT has it, in the Nimbus module. Its controls are Clouds' knobs, from 0 to 1 or from -1 to 1, not natural units. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. A soft saw chord

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The source is plain: the starting saw under a gentle envelope and a low pass at 1500 Hz, which keeps Clouds' grains from fizzing.

```calmsynth
new "Cloud Smear Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.4
set "amp env" sustain 1
set "amp env" release 2
insert "low pass" before "voice sum" audio
rename filter1 tone
set tone cutoff 1500
```

## 2. Nimbus

Nimbus goes after the voice sum, so it records the whole chord. In its granularizer mode, as it starts:

* position, 0.3: how far back in its recording the grains are read. Kept low, so they read the chord just played rather than the silence before it.
* size, 0.6: the grains' length, here long enough to hold a chord's colour.
* density, 0.6: Clouds' density knob is centred, its middle (0 here) making no grains; above it, grains come at random, more the further up. 0.6 is a thick cloud.
* texture, 0.8: the grains' window, from a box at the bottom to a smooth bell at the top, which makes them soft and, measured, much wider in stereo.
* spread, 0.8: how far grains are panned.
* feedback, 0.3, and reverb, 0.4: what comes out goes back in, and Clouds' own reverb diffuses it.

A plain reverb after it, low in the mix, is for the space macro below.
* mix, 0.6: the chord still under the cloud.

```calmsynth
insert nimbus before master audio
set nimbus1 position 0.3
set nimbus1 size 0.6
set nimbus1 density 0.6
set nimbus1 texture 0.8
set nimbus1 spread 0.8
set nimbus1 feedback 0.3
set nimbus1 reverb 0.4
set nimbus1 mix 0.6
insert reverb before master audio
set reverb1 mix 0.12
set reverb1 decay 4
set "voice sum" dB -2
```

Measured on a held chord, the texture is what makes the cloud wide: at a texture of 0.4 the two sides correlate at 0.93, nearly mono, and at 0.8 at 0.78, the sides only 9 dB under the middle. The level moves about 17 dB at no steady rate as the grains come and go: the cloud breathes on its own.

## 3. Macros

Smear, the main gesture, takes the mix to wholly wet and the grains longer, until the chord is only its cloud. Density thickens the cloud toward a dense wash, lowering the voice sum as it does, since more grains are louder. Width takes the texture and the spread to their tops: measured, the sides come from 8 dB under the middle to 4, and the cloud grows a little brighter. Feedback is left where it is: measured, from 0.3 to 0.5 it changes nothing heard on a held chord, and at 0.6 the cloud drops 6 dB, so it makes a poor macro. Space raises Clouds' own reverb and brings in a reverb after it, lowering the voice sum as it does.

```calmsynth
insert macro free
rename "free macro1" smear
modulate smear value nimbus1 mix 0 0.4
modulate smear value nimbus1 size 0 0.3
modulate smear value "voice sum" dB 0 -2
insert macro free
rename "free macro1" density
setting density macro 2
modulate density value nimbus1 density 0 0.35
modulate density value "voice sum" dB 0 -2
insert macro free
rename "free macro1" width
setting width macro 3
modulate width value nimbus1 texture 0 0.2
modulate width value nimbus1 spread 0 0.2
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value nimbus1 reverb 0 0.4
modulate space value reverb1 mix 0 0.25
modulate space value reverb1 decay 0 4
modulate space value "voice sum" dB 0 -3
save "patches/pad/Cloud Smear Pad CL.calmsynth"
```

## 4. The family

Each of these starts from Cloud Smear Pad and changes one thing or a few. Changing Nimbus's quality builds it anew; its inputs keep their rests.

### 4.1. Lo-Fi Cloud Pad

At Clouds' lowest quality, 16 kHz and 8 bits, its recording is dulled and grainy, as the module's own lo-fi setting is: the cloud sounds like a worn tape of the chord.

```calmsynth
load "patches/pad/Cloud Smear Pad CL.calmsynth"
setting nimbus1 quality "16k 8-bit stereo"
save "patches/pad/Lo-Fi Cloud Pad CL.calmsynth"
```

### 4.2. Cloud Smear Pad Bright

With the source's low pass opened to 4000 Hz, the saw reaches the grains with its upper harmonics, and the cloud is airy and glittering rather than soft.

```calmsynth
load "patches/pad/Cloud Smear Pad CL.calmsynth"
set tone cutoff 4000
save "patches/pad/Cloud Smear Pad Bright CL.calmsynth"
```

### 4.3. Cloud Smear Pad Hollow

With the source a square, which has only odd harmonics, the cloud is hollow and woody, a clarinet's colour smeared. The square carries more level through the low pass than the saw, so the voice sum comes down 3 dB.

```calmsynth
load "patches/pad/Cloud Smear Pad CL.calmsynth"
setting VA1 shape square
set "voice sum" dB -5
save "patches/pad/Cloud Smear Pad Hollow CL.calmsynth"
```
