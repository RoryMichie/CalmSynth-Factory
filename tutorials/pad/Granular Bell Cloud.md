# Granular Bell Cloud

Granular synthesis breaks a sound into grains, short stretches each faded in and out, and plays many of them at once from about a moving place in it: the sound is smeared in time into a cloud, its pitch kept, its order lost. A cloud made from a bell keeps the bell's colours, its strike and its glass, but scatters them into a shimmering, ever-changing held chord. The source here is a sound of this library: one note of Glass Bell Pad, rendered and loaded into the granular oscillator. It is built in CalmSynth from a saw straight into the voice sum.

## 1. The source

A granular oscillator plays a sample. Render one note of Glass Bell Pad, a C4 held for two and a half seconds with half a second of its tail, at 32 kHz to keep the file small:

`calmsynth --patch "patches/pad/Glass Bell Pad CL.calmsynth" render -o "wavetables/Glass Bell Pad C4 Render.wav" --notes "C4:2.5" --tail 0.5 --rate 32000`

Its first second is the bell's strike fading as the glass pad swells; the rest is the held glass pad. Both will turn up in the grains.

## 2. The envelope and the oscillator

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A slow envelope, as for any pad. Then replace VA1 with a granular oscillator, load the render into it, and embed it, so the patch carries the audio and needs no file beside it. Its root key is C4, as the note was, so at every key the grains are read at that key's pitch.

```calmsynth
new "Granular Bell Cloud.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.6
set "amp env" sustain 1
set "amp env" release 3
replace VA1 granular
sample granular1 "wavetables/Glass Bell Pad C4 Render.wav"
setting granular1 embedded on
set granular1 "end point" 2.4
```

The end point at 2.4 seconds keeps the grains out of the tail, where the note was let go, so the cloud never thins to the release.

## 3. The cloud

The playhead moves through the sample at 0.15 of its speed, so the two and a half seconds take about sixteen to cross, and it wraps round at the end point. Thirty grains a second, each a quarter of a second long, overlap about seven deep; each begins up to 0.8 seconds past the playhead, so the cloud reads from strike and glass at once; each is moved up to 0.08 of a semitone up or down, a chorus of tiny detunings; each is panned at random up to 0.8 of the way to either side; and three in ten play backwards, which softens their fronts.

```calmsynth
set granular1 scan 0.15
set granular1 length 0.25
set granular1 density 30
set granular1 "position spread" 0.8
set granular1 "pitch spread" 0.08
set granular1 "pan spread" 0.8
set granular1 reverse 0.3
```

The grains keep the sample's level, which is quiet, a single note of a pad rendered at its own loudness; the voice sum's dB makes it up below.

## 4. Chorus and room

```calmsynth
insert chorus before master audio
set chorus1 mix 0.25
insert reverb before master audio
set reverb1 mix 0.2
set reverb1 decay 5
set "voice sum" dB 18
```

Measured on a held C4, the cloud's brightness wanders over more than two octaves, from about 300 Hz to 1.8 kHz, at no steady rate, as grains of strike and of glass come and go.

## 5. Macros

Scatter, the main gesture, spreads the grains further through the sample, up to the whole of it, and widens their detuning to a quarter of a semitone, so the cloud loses its place and becomes a wash. Grain size shortens the grains, multiplying their length down to a fifth, toward a granular sparkle. Freeze slows the playhead to a stop, so the cloud hangs on one moment of the bell. Space brings in the reverb, lowering the voice sum as it does.

```calmsynth
insert macro free
rename "free macro1" scatter
modulate scatter value granular1 "position spread" 0 1.6
modulate scatter value granular1 "pitch spread" 0 0.17
insert macro free
rename "free macro1" "grain size"
setting "grain size" macro 2
modulate "grain size" value granular1 length 1 0.2
insert macro free
rename "free macro1" freeze
setting freeze macro 3
modulate freeze value granular1 scan 0 -0.15
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
modulate space value reverb1 decay 0 5
modulate space value "voice sum" dB 0 -4
save "patches/pad/Granular Bell Cloud CL.calmsynth"
```

## 6. The family

Each of these starts from Granular Bell Cloud and changes one thing or a few.

### 6.1. Granular Glass Drone

With the playhead stood still a second and a half in, where the sample is all glass pad, and the grains begun half evenly, the cloud is fuller, as every grain now reads the louder part of the sample, so the voice sum comes down 3 dB; and it is a steady drone of the glass: the bell's strike never comes round. With the playhead already still, the freeze macro sets it drifting slowly backwards instead.

```calmsynth
load "patches/pad/Granular Bell Cloud CL.calmsynth"
set granular1 scan 0
set granular1 position 1.5
set granular1 "position spread" 0.5
set granular1 regularity 0.5
set "voice sum" dB 15
save "patches/pad/Granular Glass Drone CL.calmsynth"
```

### 6.2. Granular Bell Dust

With grains only 40 milliseconds long and twelve a second, they no longer overlap: the cloud breaks into a scatter of tiny chimes across the stereo field, a texture rather than a chord.

```calmsynth
load "patches/pad/Granular Bell Cloud CL.calmsynth"
set granular1 length 0.04
set granular1 density 12
set granular1 "pan spread" 1
set "voice sum" dB 24
save "patches/pad/Granular Bell Dust CL.calmsynth"
```
