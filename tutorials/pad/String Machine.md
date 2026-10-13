# String Machine

The string machines of the 1970s, the ARP Solina above all, made their strings from an organ's insides: one set of oscillators divided down to every key, sawtooths at two footages, and an ensemble chorus that turned that plain buzz into an orchestra. The ensemble is the whole idea. It is three delay lines, each swung by a slow and a fast wobble together, mixed: the slow wobble detunes the copies against each other as a section of players is out of tune, and the fast one gives each a vibrato. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. An organ's envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A string machine's keys open and close a gate, softened by an attack and a release and no more: there is no decay, and the sustain is full. An attack of 0.35 seconds is the bow settling on the string; a release of 1.2 seconds lets each chord hang a moment.

```calmsynth
new "String Machine.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.35
set "amp env" sustain 1
set "amp env" release 1.2
```

The Solina's keys had no velocity, so neither does this: every chord is as loud as the last, which is part of its sound.

## 2. Two footages of saw

The divide-down organ's oscillators never stop: a key only opens a gate on a wave already running. Setting VA1's retrigger to free running does the same, so a note begins wherever its wave happens to be rather than at the top of a cycle. A second saw beside it, 12 semitones up, is the 4-foot register over the 8-foot, which the Solina's violin and viola stops mix.

```calmsynth
setting VA1 retrigger "free running"
insert saw beside VA1
set VA2 pitch 12
```

## 3. Thin and bright

A string machine is thin rather than full: its sound has little bottom, which is why it sits over everything without muddying it. A high pass at 180 Hz takes away the body of the lowest notes, and a gentle low pass at 3500 Hz the fizz of the top, leaving the band where a string section's bowing is.

```calmsynth
insert "low pass" before "voice sum" audio
rename filter1 tone
set tone cutoff 3500
set tone Q 0.6
insert "high pass" before tone audio
rename filter1 thinning
set thinning cutoff 180
set thinning Q 0.6
```

## 4. The ensemble

Two choruses after the voice sum, each of three copies, make the ensemble. The first swings slowly, at 0.6 Hz, about a delay of 10 milliseconds and 3 milliseconds either way: its copies drift up to a few cents apart and back, which is the section. The rate spread gives each copy a rate of its own, so they never line up. The second swings at 6 Hz, a shallow 0.4 milliseconds either way: a vibrato on each copy, the shimmer on top.

```calmsynth
insert chorus before master audio
rename chorus1 "slow ensemble"
setting "slow ensemble" copies 3
set "slow ensemble" rate 0.6
set "slow ensemble" delay 10
set "slow ensemble" depth 3
set "slow ensemble" "rate spread" 0.3
set "slow ensemble" mix 0.7
insert chorus before master audio
rename chorus1 "fast ensemble"
setting "fast ensemble" copies 3
set "fast ensemble" rate 6
set "fast ensemble" delay 6
set "fast ensemble" depth 0.4
set "fast ensemble" "rate spread" 0.3
set "fast ensemble" mix 0.5
```

Measured on a held C4, the pitch moves 13 cents, repeating at the slow rate: that wavering is what turns two saws into strings.

## 5. A room

A reverb after the ensemble, low in the mix, and the voice sum's dB to bring the patch to the library's loudness.

```calmsynth
insert reverb before master audio
set reverb1 mix 0.15
set reverb1 decay 3
set "voice sum" dB -3
```

## 6. Macros

Ensemble, the main gesture, deepens both wobbles together, from the patch as built to a seasick, detuned section. Brightness opens the low pass. Attack slows the bow, up to three seconds. Space brings in the reverb, lowering the voice sum as it does so the patch grows more distant rather than louder.

```calmsynth
insert macro free
rename "free macro1" ensemble
modulate ensemble value "slow ensemble" depth 0 4
modulate ensemble value "fast ensemble" depth 0 0.8
insert macro free
rename "free macro1" brightness
setting brightness macro 2
modulate brightness value tone cutoff 0 6000
insert macro free
rename "free macro1" attack
setting attack macro 3
modulate attack value "amp env" attack 0 3
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
modulate space value reverb1 decay 0 5
modulate space value "voice sum" dB 0 -4
save "patches/pad/String Machine CL.calmsynth"
```

## 7. The family

Each of these starts from String Machine and changes one thing or a few.

### 7.1. String Machine Cellos

With the second saw an octave down instead of up, and the high pass lower, the machine plays the 16-foot under the 8-foot: the cello and bass register, darker and heavier.

```calmsynth
load "patches/pad/String Machine CL.calmsynth"
set VA2 pitch -12
set thinning cutoff 60
set tone cutoff 2500
set "voice sum" dB -4
save "patches/pad/String Machine Cellos CL.calmsynth"
```

### 7.2. String Machine Violins

With the high pass at 400 Hz and the low pass opened to 7000, only the bright violin register is left, the sound that floated over disco records.

```calmsynth
load "patches/pad/String Machine CL.calmsynth"
set thinning cutoff 400
set tone cutoff 7000
set "voice sum" dB -2
save "patches/pad/String Machine Violins CL.calmsynth"
```

### 7.3. String Machine Slow

With an attack of 1.5 seconds and a release of 3, the strings swell in under a passage and hang after it.

```calmsynth
load "patches/pad/String Machine CL.calmsynth"
set "amp env" attack 1.5
set "amp env" release 3
save "patches/pad/String Machine Slow CL.calmsynth"
```
