# Lo-fi Tape Keys

Lo-fi hip hop's keys are a plain, soft synth piano made to sound as if it has been through a cassette deck and an old sampler. The cassette gives wow, the pitch drifting slowly sharp and flat as the tape's speed wanders, and flutter, a faster, smaller waver from the capstan. The sampler gives a lower sample rate and fewer bits. Each is used lightly: the wow just enough to make a held chord seasick, the sampler's grit under the sound rather than on top of it.

## 1. The synth piano

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The starting saw becomes a triangle, and a sine beside it plays an octave up: a soft tone with a little shine above it. They go through a low pass at 900 Hz, and an envelope on the voice sum's amplitude, exponential with no sustain, lets each note fall 60 dB in 3 seconds as a struck note does.

```calmsynth
new "Lo-fi Tape Keys.calmsynth"
replace WT1 saw
setting VA1 shape triangle
insert sine beside VA1
set VA2 pitch 12
insert "low pass" before "voice sum" audio
rename filter1 filter
set filter cutoff 900
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
rename mod1 "amp depth"
setting "amp env" "decay shape" exponential
setting "amp env" "release shape" exponential
set "amp env" attack 0.003
set "amp env" decay 3
set "amp env" sustain 0
set "amp env" release 0.5
```

## 2. The pluck and the touch

A second envelope opens the filter by 2500 Hz at the start of each note and falls 60 dB in 0.6 seconds, so the note has a soft pluck at its front, the hammer of a cheap keyboard. Velocity adds to how far it opens, from 2000 Hz less at the softest to 1000 more at the hardest, and to the voice sum's dB, 10 dB quieter at the softest; the voice sum's own dB, -2, sets the patch's loudness.

```calmsynth
insert envelope free
rename "free env1" "tone env"
modulate "tone env" level filter cutoff 0 2500
rename mod1 "tone depth"
setting "tone env" "decay shape" exponential
set "tone env" attack 0
set "tone env" decay 0.6
set "tone env" sustain 0
modulate note velocity "tone depth" maximum -2000 1000
rename mod1 "velocity tone"
modulate note velocity "voice sum" dB -10 0
rename mod1 "velocity level"
set "voice sum" dB -2
```

## 3. Wow and flutter

A tape deck's wow is the whole recording's pitch moving, so it belongs after the voice sum, on everything at once. A delay whose time moves bends the pitch of everything through it, as tape running faster and slower past the head does: as the time grows the sound is drawn out and flat, and as it shrinks it is squeezed and sharp. The delay rests at 5 milliseconds, too short to hear as a delay.

A sine at 0.5 Hz swings the time 2 milliseconds either way. The pitch moves by how fast the time changes, the most being 2 pi times the rate times the swing, 2 pi times 0.5 times 0.002, about 0.6 percent: 11 cents sharp and flat, once every two seconds. A second sine at 6 Hz swings it 20 microseconds either way, 2 pi times 6 times 0.00002, about 1.3 cents, the flutter.

```calmsynth
insert delay before master audio
rename delay1 tape
set tape time 0.005
setting tape longest 0.05
insert sine free
rename "free VA1" wow
set wow frequency 0.5
modulate wow audio tape time -0.002 0.002
rename mod1 "wow depth"
insert sine free
rename "free VA1" flutter
set flutter frequency 6
modulate flutter audio tape time -0.00002 0.00002
rename mod1 "flutter depth"
```

## 4. The sampler

An old sampler kept fewer samples a second and fewer bits a sample. A sample and hold put into the path takes a value of the sound so many times a second and holds it until the next: at 12 kHz, everything above 6 kHz folds back down as aliasing, a metallic haze over the top of the note, and the steps add a faint whine. A bit crusher after it rounds every sample to 10 bits; mixed in at 0.4, it adds a grain under the quiet ends of the notes without making the loud parts harsh.

```calmsynth
insert "sample and hold" before master audio
rename S&H1 sampler
set sampler frequency 12000
insert "bit crusher" before master audio
rename crush1 bits
set bits bits 10
set bits mix 0.4
```

## 5. A little room

```calmsynth
insert reverb before master audio
rename reverb1 room
set room decay 1.6
set room mix 0.15
```

## 6. Macros

Wow deepens the wow from 2 to 5 milliseconds either way, about 27 cents at the top, a tape that has been left in the sun. Crush brings the sampler down to 4 kHz and the bits down to 8, mixed in fully at the top. Muffle closes the filter by up to 600 Hz, to 300, as a worn tape loses its top, and space adds to the room.

```calmsynth
insert macro free
rename "free macro1" "wow amount"
modulate "wow amount" value "wow depth" minimum 0 -0.003
rename mod1 "wow amount down"
modulate "wow amount" value "wow depth" maximum 0 0.003
rename mod1 "wow amount up"
insert macro free
rename "free macro1" crush
setting crush macro 2
modulate crush value sampler frequency 0 -8000
rename mod1 "crush rate"
modulate crush value bits bits 0 -2
modulate crush value bits mix 0 0.6
insert macro free
rename "free macro1" muffle
setting muffle macro 3
modulate muffle value filter cutoff 0 -600
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value room mix 0 0.25
save "patches/key/Lo-fi Tape Keys CL.calmsynth"
```

## 7. The family

### 7.1. Warped Tape Keys

The wow slower and deeper, 4 milliseconds either way at 0.3 Hz, about 13 cents each way but drawn out over three seconds, so a held chord leans one way and then the other: the warped record of chillout.

```calmsynth
load "patches/key/Lo-fi Tape Keys CL.calmsynth"
set wow frequency 0.3
set "wow depth" minimum -0.004
set "wow depth" maximum 0.004
save "patches/key/Warped Tape Keys CL.calmsynth"
```

### 7.2. Crushed Sampler Keys

The sampler at 6 kHz and the bits at 8, mixed in at 0.6: the keys as a twelve-bit sampler from the late eighties would have kept them, aliasing and all. Its crush macro takes the sampler down 3000 Hz rather than 8000, to 3 kHz, since a sample and hold at no hertz holds one value for ever.

```calmsynth
load "patches/key/Lo-fi Tape Keys CL.calmsynth"
set sampler frequency 6000
set bits bits 8
set bits mix 0.6
set "crush rate" maximum -3000
set "voice sum" dB -2
save "patches/key/Crushed Sampler Keys CL.calmsynth"
```

### 7.3. Cassette Felt Keys

The triangle a sine and the filter lower, at 500 Hz, with a slower, gentler pluck: a soft, muffled note like a felt piano recorded on a dictaphone.

```calmsynth
load "patches/key/Lo-fi Tape Keys CL.calmsynth"
setting VA1 shape sine
set filter cutoff 500
set "tone env" decay 1.2
set "tone depth" maximum 1500
set "voice sum" dB -3
save "patches/key/Cassette Felt Keys CL.calmsynth"
```
