# Sub Impact

The impact is the hit that lands on the drop: a low sine falling in pitch, the sub drop, under a short burst of noise for the crack, with a reverb tail behind. Each part is simple; the idea is in how they are stacked. The sine's pitch falls along an exponential envelope, so it sweeps fast at first and slows as it nears the bottom, as a drum's skin does. A soft clipper over the sine and the noise together rounds their peaks into one hit, so the impact can be loud without its crest running past the limit.

## 1. The sub drop

Make the saw a sine, named sub, and set its pitch 30 semitones down: played at C4, it settles at F sharp 1, 46 Hz, the bottom of what most speakers give. An envelope on the voice sum's amplitude, one-shot so a short tap plays the whole hit, decays over 3.5 seconds with a halfway of 0.35, so the level falls early and the tail is long and quiet.

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A second envelope, the drop, adds 0 to 30 semitones to the sub's pitch: the hit starts on the note played and falls to the 46 Hz floor. Its decay is exponential, 1.2 seconds to fall 60 dB, so the fall is fastest at the start: tapped, the pitch is 262 Hz at the strike, 122 Hz a tenth of a second later and 80 Hz at two tenths, a thud, and it glides the last few hertz to 46 under the tail.

```calmsynth
new "Sub Impact.calmsynth"
replace WT1 saw
setting VA1 shape sine
rename VA1 sub
set sub pitch -30
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" mode one-shot
set "amp env" attack 0.002
set "amp env" decay 3.5
set "amp env" "decay halfway" 0.35
set "amp env" sustain 0
insert envelope free
rename "free env1" "drop env"
setting "drop env" mode one-shot
setting "drop env" "decay shape" exponential
set "drop env" attack 0
set "drop env" decay 1.2
set "drop env" sustain 0
modulate "drop env" level sub pitch 0 30
rename mod2 drop
```

## 2. The crack

White noise through a low pass and a gain, each inserted free and wired by hand, goes into the voice sum beside the sub. A third envelope, the burst, falls 60 dB in 0.6 seconds; it multiplies the gain's amplitude and adds 0 to 6000 Hz to the low pass's cutoff, which rests at 300 Hz. So the noise starts bright and loud and closes as it fades, a crack that turns into a rumble.

```calmsynth
insert "white noise" free
rename "free noise1" noise
insert "low pass" free
rename "free filter1" "noise filter"
insert gain free
rename "free gain1" burst
connect noise audio "noise filter" audio
connect "noise filter" audio burst audio
connect burst audio "voice sum" audio
insert envelope free
rename "free env1" "burst env"
setting "burst env" mode one-shot
setting "burst env" "decay shape" exponential
set "burst env" attack 0
set "burst env" decay 0.6
set "burst env" sustain 0
modulate "burst env" level burst amplitude 0 1
set "noise filter" cutoff 300
modulate "burst env" level "noise filter" cutoff 0 6000
set burst dB 6
```

## 3. The tail

A reverb after the voice sum, with a mix of 0.2 and a decay of 4 seconds, gives the hit a room to land in.

```calmsynth
insert reverb before master audio
rename reverb1 space
set space mix 0.2
set space decay 4
```

## 4. Glue

A soft clipper after the reverb takes the sub, the noise, and the tail together. Driven by 12 dB, it rounds the first instant of the hit, where all three are at their loudest, and adds odd harmonics to the sub, which let a 46 Hz note be heard on speakers that cannot play 46 Hz. The quiet tail passes through it 12 dB louder and unshaped, so it also brings the tail up under the hit. Its output never passes full scale, so a gain after it, named level, sets the peak as surely as the loudness, whatever the macros do before it.

```calmsynth
insert "soft clipper" before master audio
rename distortion1 glue
set glue drive 12
insert gain before master audio
rename gain1 level
set level dB -6
```

## 5. Macros

Size adds up to 4 seconds to the hit's decay and the reverb's, from a tight hit to a long cinematic one. Crack adds up to 6 dB to the noise burst. Space amount adds up to 0.35 to the reverb's mix and takes 2 dB off the voice sum, so the clipper is not driven harder by the tail.

```calmsynth
insert macro free
rename "free macro1" size
modulate size value "amp env" decay 0 4
modulate size value space decay 0 4
insert macro free
rename "free macro1" crack
setting crack macro 2
modulate crack value burst dB 0 6
insert macro free
rename "free macro1" "space amount"
setting "space amount" macro 3
modulate "space amount" value space mix 0 0.35
modulate "space amount" value "voice sum" dB 0 -2
save "patches/fx/Sub Impact CL.calmsynth"
```

## 6. The family

Each of these starts from Sub Impact and changes one thing or a few.

### 6.1. Sub Drop

The sub alone, with the noise taken out, and its fall slowed to 3 seconds: the long sub drop that sits under the first bar of a drop. With nothing to crack, the crack macro is removed too.

```calmsynth
load "patches/fx/Sub Impact CL.calmsynth"
remove crack
remove burst
remove "noise filter"
remove noise
remove "burst env"
set "drop env" decay 3
set level dB -6
save "patches/fx/Sub Drop CL.calmsynth"
```

### 6.2. Boom Hit

The drop falls 60 dB in 0.25 seconds and the hit lasts 2 seconds: a short cinematic boom, nearer a huge kick than a sub drop.

```calmsynth
load "patches/fx/Sub Impact CL.calmsynth"
set "drop env" decay 0.25
set "amp env" decay 2
set level dB -6
save "patches/fx/Boom Hit CL.calmsynth"
```

### 6.3. Distant Impact

The noise's low pass resting at 150 Hz and its burst falling over 1.5 seconds, so the crack is a rumble, and the reverb wetter and longer: the same hit heard from far off, behind the mix rather than on top of it.

```calmsynth
load "patches/fx/Sub Impact CL.calmsynth"
set "noise filter" cutoff 150
set "burst env" decay 1.5
set space mix 0.45
set space decay 7
set level dB -8
save "patches/fx/Distant Impact CL.calmsynth"
```

### 6.4. Hard Impact

The glue made a hard clipper, driven 18 dB: the sub's sine becomes nearly square at its peak and the crack is flattened into the hit, for the brutal end of trailer music.

```calmsynth
load "patches/fx/Sub Impact CL.calmsynth"
setting glue shape hard
set glue drive 18
set level dB -10
save "patches/fx/Hard Impact CL.calmsynth"
```
