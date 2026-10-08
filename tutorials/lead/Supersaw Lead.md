# Supersaw Lead

The Roland JP-8000's supersaw is seven sawtooth oscillators played at once, one at the note and three pairs detuned either side of it, the outer pairs much further out than the inner. Their beating against each other is the sound of trance: one note is a crowd of saws drifting in and out of step. The wavetable oscillator's unison is built for it: so many copies, a detune to the outermost pair, and a detune curve that bunches the copies towards the middle as the JP-8000's did. Here it is built from the starting patch.

## 1. A saw table

A new wavetable oscillator plays a sine. Put one beside VA1, so it takes VA1's place into the voice sum, remove VA1, and write a saw into its table: every harmonic h at 1 / h of full scale.

```calmsynth
new "Supersaw Lead.calmsynth"
insert wavetable beside VA1
remove VA1
table harmonics WT1 "1 / h"
table rename WT1 saw
```

## 2. Seven saws

The unison makes the copies. Seven is the JP-8000's number. The detune is in semitones from the note to the outermost pair; 0.4 semitones is about where a trance lead sits, a little under half the JP-8000's travel. The detune curve rests at 1.5, which spaces the seven so that the inner pair is a fifth of the way out and the middle pair half of it, near the spacing measured from the JP-8000 itself (the inner pair a fifth, the middle a little over a half). The blend of 0.8 keeps the copy at the note a little louder than each pair around it, as the JP-8000's mix did, and the spread of 1 puts each pair's two copies on opposite sides, so the sound is wide.

Each copy should start at its own place in its cycle, or every note begins with all seven in step, one loud saw that then falls apart. A random phase of 1 draws each copy's start afresh at every note.

```calmsynth
setting WT1 unison 7
set WT1 detune 0.4
setting WT1 "random phase" 1
```

Seven saws at random phases beat against each other at the differences of their pitches, a few times a second, so a held note's level wanders by several dB from moment to moment. That wander is the supersaw; it is what keeps a held chord alive.

## 3. The amplitude envelope

An envelope on the voice sum's amplitude, which multiplies it from 0 to 1, gives each note a quick start, a full sustain, and a quarter-second release that lets one note pass into the next.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.01
set "amp env" sustain 1
set "amp env" release 0.25
```

## 4. The JP-8000's high pass

The JP-8000 follows its supersaw with a high pass that tracks the note, its cutoff at the note's fundamental. It thins the bottom of the crowd, where seven fundamentals beating would make the low end throb, and leaves room under the lead for a bass. A high pass with key tracking of 1 and its cutoff at 440 Hz has its cutoff at the A's own pitch for an A, and at every other note's fundamental likewise.

```calmsynth
insert "high pass" before "voice sum" audio
rename filter1 "fundamental cut"
set "fundamental cut" cutoff 440
setting "fundamental cut" "key tracking" 1
```

## 5. Tone and space

A low pass, named the tone filter, at 12 kHz takes off only the very top, where seven saws are harsh, and a macro can bring it down later. A lush reverb after the voice sum, at a mix of 0.12, puts the lead in a room without washing it out. The voice sum's dB sets the patch's loudness; seven saws at random phases now and then line up into a peak some 12 dB above their loudness, so the patch sits a little under the library's usual level to keep those peaks clear of clipping.

```calmsynth
insert "low pass" before "voice sum" audio
rename filter1 "tone filter"
set "tone filter" cutoff 12000
insert "lush reverb" before master audio
rename "lush reverb1" reverb
set reverb mix 0.12
set "voice sum" dB -5.5
```

## 6. Macros

The supersaw's main gesture is its detune: from a chorused single saw near 0 to a smeared wall of sound past a semitone. Macro 1 adds 0 to 1.2 semitones to it.

The tone macro closes the low pass. Hertz are not heard evenly; octaves are. So the macro goes through a function, whose formula makes a cutoff in hertz from it: 12000 times 2 to the power of -5 x, so the macro's travel takes the cutoff down an even five octaves, from 12 kHz to 375 Hz. The tone filter's cutoff rests at 0 and the function's output adds to it; the function declares its output from 375 to 12000, and a modulation with those ends, named the tone range, passes its numbers through unchanged.

Space adds to the reverb's mix, up to 0.35; as the mix rises the dry sound falls, so space also raises the voice sum by up to 2.5 dB, and the patch keeps its loudness as it grows wetter.

```calmsynth
insert macro free
rename "free macro1" detune
modulate detune value WT1 detune 0 1.2
insert function free
rename "free fn1" "tone curve"
setting "tone curve" formula "12000 * 2 ^ (-5 * x)"
set "tone filter" cutoff 0
modulate "tone curve" out "tone filter" cutoff 375 12000
rename mod3 "tone range"
insert macro free
rename "free macro1" tone
setting tone macro 2
modulate tone value "tone curve" x 0 1
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value reverb mix 0 0.23
modulate space value "voice sum" dB 0 2.5
save "patches/lead/Supersaw Lead CL.calmsynth"
```

## 7. The family

Each starts from Supersaw Lead and changes a few things.

### 7.1. Hypersaw Lead

Sixteen copies, the unison's most, at twice the detune: the copies are so many that their beating no longer sounds as separate drifts but as a dense shimmer, the "hypersaw" of later trance and big-room records.

```calmsynth
load "patches/lead/Supersaw Lead CL.calmsynth"
setting WT1 unison 16
set WT1 detune 0.8
set "voice sum" dB -5.5
save "patches/lead/Hypersaw Lead CL.calmsynth"
```

### 7.2. Supersaw Octaves

A second supersaw an octave up, beside the first, so it shares its filters: the trance lead doubled at the octave, which cuts through a full mix. Its table is written the same way, and its unison set to match.

```calmsynth
load "patches/lead/Supersaw Lead CL.calmsynth"
insert wavetable beside WT1
table harmonics WT2 "1 / h"
table rename WT2 saw
setting WT2 unison 7
set WT2 detune 0.4
setting WT2 "random phase" 1
set WT2 pitch 12
modulate detune value WT2 detune 0 1.2
set "voice sum" dB -8.5
save "patches/lead/Supersaw Octaves CL.calmsynth"
```

### 7.3. Supersaw Pad

A slow attack and a long release turn the lead into a pad of held chords, and the low pass at 5 kHz makes it sit behind a lead: the tone curve's formula is changed to start there and fall four octaves, and the tone range is given the new curve's ends, 312.5 and 5000, so it still passes the numbers through unchanged. More of the reverb is in from the start.

```calmsynth
load "patches/lead/Supersaw Lead CL.calmsynth"
set "amp env" attack 0.6
set "amp env" release 1.5
setting "tone curve" formula "5000 * 2 ^ (-4 * x)"
set "tone range" minimum 312.5
set "tone range" maximum 5000
set reverb mix 0.2
set "voice sum" dB -9
save "patches/pad/Supersaw Pad CL.calmsynth"
```
