# Glitch Stutter

The buffer glitch catches one period of whatever is sounding when a note begins and plays it over and over, a CD skipping on the note. Fed a saw and white noise together, the period it catches is a different scrap of noise on every note, so every note has its own buzzing, digital timbre. The second idea makes it stutter: a sample and hold throws a die every sixteenth note, and a function turns the throw into one of four pitches for the loop to jump to.

## 1. A saw and noise, caught

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. Put white noise beside the saw, so both go into the voice sum, and then a buffer glitch before the voice sum's audio, so it takes both. Its tuning is set to exact, read between samples, so the loop plays at the note's pitch rather than up to a few hertz flat. An envelope on the voice sum's amplitude, held at 1 while the key is down and released in 50 milliseconds, ends each note cleanly.

```calmsynth
new "Glitch Stutter.calmsynth"
replace WT1 saw
insert "white noise" beside VA1
insert "buffer glitch" before "voice sum" audio
rename glitch1 glitch
setting glitch tuning exact
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" sustain 1
set "amp env" release 0.05
```

Played now, each note is a steady tone at its pitch whose timbre is whatever the saw and the noise were doing in the note's first few milliseconds.

## 2. The die

A sample and hold inserted free gives a random value from -1 to 1, held until the next is drawn. Made per voice and restarted with every note, it draws its first value as the note begins; with tempo sync on and a frequency of 8 Hz, it draws again every sixteenth note at the host's tempo.

A function of the draw, made to take -1 to 1, gives one of four pitches, each as likely as the others: an octave down, a fourth down, the note, or a fifth up. Its formula reads "if x is below -0.5, -12; if below 0, -5; if below 0.5, 0; otherwise 7". Modulated into the glitch's pitch by the function's own lowest and highest, -12 and 7, its semitones pass straight through, and the loop jumps between them as a glitched arpeggio. Rename that modulation "step range", as a variation changes it.

```calmsynth
insert "sample and hold" free
rename "free S&H1" dice
voicing dice per-voice
setting dice retrigger "every note"
setting dice "tempo sync" on
set dice frequency 8
insert function free
rename "free fn1" steps
setting steps range -- "-1 to 1"
setting steps formula "if(x < -0.5, -12, if(x < 0, -5, if(x < 0.5, 0, 7)))"
modulate dice audio steps x -1 1
modulate steps out glitch pitch -12 7
rename mod3 "step range"
```

## 3. Crush

A sample and hold inserted into the path of sound, before the voice sum's audio, takes its input rather than random values: it holds each sample of the glitch for as long as its frequency says, bringing the sound's sample rate down, the grit of an early sampler, with tones folding down from above the new rate. Made per voice, as the glitch is. Its frequency rests at 0 and a function gives it all its hertz, 12000 times 2 to the power of -2.585 x: at x = 0 it is 12000 Hz, where little of this sound is held long enough to be heard, and at x = 1 it is 2000 Hz, six times lower, every step of x the same musical distance. A macro moves x.

```calmsynth
insert "sample and hold" before "voice sum" audio
rename "S&H1" downsample
voicing downsample per-voice
set downsample frequency 0
insert function free
rename "free fn1" "crush curve"
setting "crush curve" formula "12000 * 2 ^ (-2.585 * x)"
modulate "crush curve" out downsample frequency 2000 12000
rename mod3 "crush range"
set "voice sum" dB -3
```

## 4. Macros

Rate adds up to 8 Hz to the die, from sixteenth notes to thirty-second notes. Decay takes up to 0.02 off the glitch's feedback, so each time round the loop keeps 98 percent: at 200 Hz, 200 times a second, it falls about 35 dB a second, and each step of the arpeggio fades as it plays. Crush moves the function's x from 0 to 1, taking the downsampler from 12000 Hz to 2000, where only the lowest notes keep their pitch clear.

```calmsynth
insert macro free
rename "free macro1" rate
modulate rate value dice frequency 0 8
insert macro free
rename "free macro1" decay
setting decay macro 2
modulate decay value glitch feedback 0 -0.02
insert macro free
rename "free macro1" crush
setting crush macro 3
modulate crush value "crush curve" x 0 1
save "patches/fx/Glitch Stutter CL.calmsynth"
```

## 5. The family

Each of these starts from Glitch Stutter and changes one thing or a few.

### 5.1. Glitch Pluck

With the die and its rate macro taken out, a feedback of 0.996, and the glitch's tone at 4000 Hz, the loop is Karplus and Strong's plucked string: a delay one period long, fed back through a low pass, struck by the burst of saw and noise it caught. Each time round the low pass takes a little more of the top, so the note starts bright and mellows as it fades, as a plucked string does. The release is lengthened to 0.3 seconds so the string rings on a little after the key.

```calmsynth
load "patches/fx/Glitch Stutter CL.calmsynth"
remove dice
remove steps
remove rate
set glitch feedback 0.996
set glitch tone 4000
set "amp env" release 0.3
set "voice sum" dB 1
save "patches/pluck/Glitch Pluck CL.calmsynth"
```

### 5.2. Glitch Arp Octaves

The die at 16 Hz, thirty-second notes, and the function giving only the note or the octave above, its step range taken to match: the skittering octave arpeggio of glitch hop.

```calmsynth
load "patches/fx/Glitch Stutter CL.calmsynth"
set dice frequency 16
setting steps formula "if(x < 0, 0, 12)"
set "step range" minimum 0
set "step range" maximum 12
save "patches/fx/Glitch Arp Octaves CL.calmsynth"
```

### 5.3. Crushed Glitch

The function made to run from 3000 Hz to 1000, with the crush range to match: everything above 1500 Hz folds back down, a dirty, aliased glitch, and the crush macro takes it lower still.

```calmsynth
load "patches/fx/Glitch Stutter CL.calmsynth"
setting "crush curve" formula "3000 * 2 ^ (-1.585 * x)"
set "crush range" minimum 1000
set "crush range" maximum 3000
set "voice sum" dB -2
save "patches/fx/Crushed Glitch CL.calmsynth"
```
