# Sine 808

The modern 808 is a bass played as a melody: one note at a time, sliding between notes, each note starting well above its pitch and falling onto it within a tenth of a second. Under all the distortion that is usually added, it is a sine and a pitch envelope. This tutorial builds that core and measures the fall, which every other patch in this folder keeps. studies/modern-808s.md has the measurements of the commercial presets this follows.

## 1. A sine played legato

The starting patch is a wavetable oscillator playing a sine into the voice sum. An 808 line is mono: a key pressed while another is held does not start a new note but moves the one note there, gliding. The glide is a straight line in semitones and takes the same time whatever the interval, 80 milliseconds here, the median of the commercial presets that glide. The note played is the note heard: at F1 the fundamental is 43.65 Hz.

An envelope on the voice sum's amplitude, multiplying it from 0 to 1, gives each note a one-millisecond start, holds it at full while the key is down, and lets it go in a tenth of a second. Because the patch glides, the envelope is not begun again when a slide moves the note, so a slide is a change of pitch and nothing else.

```calmsynth
new "Sine 808.calmsynth"
mono glide
glide time 0.08
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.001
set "amp env" sustain 1
set "amp env" release 0.1
```

Played now it is a pure sub-bass: one partial, nothing above it. Through a high pass at 100 Hz, which is about what a phone's speaker does, it loses 21 LU and is all but gone.

## 2. The pitch drop

A second envelope adds to the oscillator's pitch, in semitones. At the start of a note it is at 1, so the note begins 24 semitones, two octaves, above its pitch; its decay is exponential, so the pitch falls as

```text
offset(t) = 24 * e^(-t / tau)    semitones,    tau = 0.27 s / 6.91 = 39 ms
```

since an exponential decay's time in CalmSynth is the time to fall 60 dB, which is 6.91 time constants. Two octaves and 39 milliseconds are the medians of the commercial presets measured: the offset is 18.6 semitones at 10 ms, 14.4 at 20 ms, 6.6 at 50 ms, 1.8 at 100 ms, and gone by 200 ms. That is too fast to hear as a sweep. It is heard as the note's punch: a thump with a pitch to it, which the ear takes for the front of the note.

The drum the instrument is named after does something smaller: a TR-808's kick starts about 2 semitones sharp and sinks over 150 to 300 ms. The modern drop is ten times deeper and three times quicker.

```calmsynth
insert envelope free
rename "free env1" "pitch env"
modulate "pitch env" level WT1 pitch 0 24 --name drop
setting "pitch env" "decay shape" exponential
set "pitch env" attack 0
set "pitch env" decay 0.27
set "pitch env" sustain 0
```

The modulation is named drop so that a macro can reach its depth. The pitch envelope, like the amplitude's, is not begun again on a slide: a note slid to has no punch of its own, which is how most 808 lines are played.

## 3. Macros

Three macros: how far the note falls (drop, 12 semitones more at the top), how long the fall takes (punch, the decay up to 0.8 s, where the fall is heard as a swoop), and how long a note rings after its key (release, up to 0.6 s more). The voice sum's dB sets the patch's loudness for browsing.

```calmsynth
insert macro free
rename "free macro1" "drop depth"
modulate "drop depth" value drop maximum 0 12
insert macro free
rename "free macro1" punch
setting punch macro 2
modulate punch value "pitch env" decay 0 0.53
insert macro free
rename "free macro1" release
setting release macro 3
modulate release value "amp env" release 0 0.6
set "voice sum" dB 0.5
save "patches/modern 808s/Sine 808 CL.calmsynth"
```

## 4. The family

### 4.1. Sine 808 Swoop

A deeper, slower drop, three octaves falling with a time constant of 116 ms: the fall is heard as a swoop into each note rather than a punch.

```calmsynth
load "patches/modern 808s/Sine 808 CL.calmsynth"
set drop maximum 36
set "pitch env" decay 0.8
save "patches/modern 808s/Sine 808 Swoop CL.calmsynth"
```

### 4.2. Sine 808 Fading

A third of the commercial presets let the note die away while the key is held, as the drum does. The amplitude envelope's sustain goes to 0 and its decay becomes exponential, 2 seconds to fall 60 dB, their median. A note that fades is quieter over the phrase, so the voice sum comes up 5 dB.

```calmsynth
load "patches/modern 808s/Sine 808 CL.calmsynth"
set "amp env" sustain 0
setting "amp env" "decay shape" exponential
set "amp env" decay 2
set "voice sum" dB 5.5
save "patches/modern 808s/Sine 808 Fading CL.calmsynth"
```

### 4.3. Sine 808 Retrigger

The pitch envelope begins again on every slide, so the note slid to has the punch as well, falling onto the glide's line. Two in five of the commercial presets that glide do this.

```calmsynth
load "patches/modern 808s/Sine 808 CL.calmsynth"
setting "pitch env" "retrigger on glide" on
save "patches/modern 808s/Sine 808 Retrigger CL.calmsynth"
```

### 4.4. Sine 808 Always

Glide always on: a note begun after every key has been let go still slides, from where the last note's pitch was, however long the gap. It is still a new note, so its pitch drop and its amplitude envelope begin, and the drop falls onto the glide's line. 16 of the 42 gliding presets measured do this.

```calmsynth
load "patches/modern 808s/Sine 808 CL.calmsynth"
glide always on
save "patches/modern 808s/Sine 808 Always CL.calmsynth"
```

### 4.5. Sine 808 Slow Slide

A 300 ms glide whose halfway is 0.25: halfway through the glide's time the pitch has gone only a quarter of the way, so it hangs on the old note and then rushes into the new one. That is Serum's glide curve at about 0.39 on its knob. At 80 ms a bend is barely heard; at 300 ms it is the shape of the slide.

```calmsynth
load "patches/modern 808s/Sine 808 CL.calmsynth"
glide time 0.3
glide halfway 0.25
save "patches/modern 808s/Sine 808 Slow Slide CL.calmsynth"
```
