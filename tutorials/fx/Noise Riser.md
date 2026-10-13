# Noise Riser

The riser is the build before a drop: white noise through a low pass that opens over a bar, getting louder as it goes, often with a pitched tone climbing inside it. Two ideas carry it. The first is one envelope with a long attack moving everything at once, its time synced to the host's tempo so that the rise lasts a bar at any tempo. The second is that the filter must be swept in octaves, not in hertz, or it hangs at the top and dives at the end. Here it is built from the starting patch.

## 1. Noise and a synced envelope

Replace the starting oscillator, WT1, with white noise. An envelope on the voice sum's amplitude, multiplying it from 0 to 1, is the rise. With tempo sync on, its seconds are divided by the tempo over 120, so a second is a minim at any tempo: an attack of 2 seconds is one bar of four beats, whatever the host plays at. The sustain of 1 holds the top for as long as the key is held, so the player decides where the rise ends by letting go at the drop, and the release of 0.4 seconds lets it fall away rather than stop dead.

```calmsynth
new "Noise Riser.calmsynth"
replace WT1 "white noise"
insert envelope free
rename "free env1" rise
modulate rise level "voice sum" amplitude 0 1
setting rise "tempo sync" on
set rise attack 2
set rise sustain 1
set rise release 0.4
```

The attack is a straight line in amplitude, which is not a straight line to the ear: a tenth of the way in it is already only 20 dB below the top, and halfway only 6 dB below, so most of what the ear hears as rising comes early. The filter in the next step does the rest of the rising.

## 2. A low pass swept in octaves

Put a low pass before the voice sum's audio. Its cutoff rests at 0 and is given all its hertz by a function of the envelope, so the rest does not add to the sweep. The function's formula, 20000 times 2 to the power of 8 times x less 1, is 78 Hz at x = 0 and 20 kHz at x = 1, and every tenth of the way between is the same musical distance, eight tenths of an octave. Modulated into the cutoff by the function's own lowest and highest, 78.125 and 20000, its numbers pass straight through. A Q of 3 gives the cutoff a whistle that is heard climbing through the noise.

```calmsynth
insert "low pass" before "voice sum" audio
rename filter1 filter
set filter cutoff 0
set filter Q 3
insert function free
rename "free fn1" sweep
setting sweep formula "20000 * 2 ^ (8 * (x - 1))"
modulate rise level sweep x 0 1
modulate sweep out filter cutoff 78.125 20000
```

Tapping the cutoff shows the sweep: 312 Hz half a second into the bar, 1250 Hz at one second, 20 kHz at two: two octaves every half second. Swept in hertz instead, the cutoff would pass 10 kHz halfway through and spend the whole second half in the top octave, where noise barely changes.

## 3. A tone that climbs

A saw inside the noise gives the rise a pitch to follow. Insert it free, which makes an LFO, and turn it back into a sound: per voice, following the key, its edges smoothed, starting afresh on every note. Through a gain at -6 dB it goes into the same filter, so it brightens as the noise does. The envelope adds 0 to 24 semitones to its pitch: it starts on the note played and ends two octaves above it. Rename the modulation "pitch rise", as the family changes it.

```calmsynth
insert saw free
rename "free VA1" tone
voicing tone per-voice
setting tone "key tracking" 1
setting tone "edge smoothing" smooth
setting tone retrigger "every note"
insert gain free
rename "free gain1" "tone level"
connect tone audio "tone level" audio
connect "tone level" audio filter audio
set "tone level" dB -6
modulate rise level tone pitch 0 24
rename mod4 "pitch rise"
```

## 4. Space and loudness

A reverb after the voice sum, with a mix of 0.15 and a decay of 3 seconds, puts the top of the rise in a room without washing out the start. The voice sum's dB brings the held top to the library's loudness.

```calmsynth
insert reverb before master audio
rename reverb1 space
set space mix 0.15
set space decay 3
set "voice sum" dB -4.5
```

## 5. Macros

Length adds up to 6 seconds to the attack, so the rise is a bar at 0, two bars at a third, and four bars at the top. Whistle adds up to 5 to the filter's Q, so the cutoff sings louder as it climbs; the resonance makes the patch louder too, by about 3 dB at the top, so the same macro takes 3 dB off the voice sum. Space amount adds up to 0.35 to the reverb's mix and takes 2 dB off the voice sum, as the reverb's tail piles on the rise's peak.

```calmsynth
insert macro free
rename "free macro1" length
modulate length value rise attack 0 6
insert macro free
rename "free macro1" whistle
setting whistle macro 2
modulate whistle value filter Q 0 5
modulate whistle value "voice sum" dB 0 -3
insert macro free
rename "free macro1" "space amount"
setting "space amount" macro 3
modulate "space amount" value space mix 0 0.35
modulate "space amount" value "voice sum" dB 0 -2
save "patches/fx/Noise Riser CL.calmsynth"
```

## 6. The family

Each of these starts from Noise Riser and changes one thing or a few.

### 6.1. Noise Riser 4 Bars

The attack at 8 seconds is four bars, the length most builds run to.

```calmsynth
load "patches/fx/Noise Riser CL.calmsynth"
set rise attack 8
save "patches/fx/Noise Riser 4 Bars CL.calmsynth"
```

### 6.2. Stutter Riser

A square LFO multiplies the voice sum's amplitude from 0 to 1, chopping the rise into notes, and the envelope speeds it up as it climbs: it rests at 4 Hz, eighth notes at 120, and the envelope adds 12, so it ends at 16 Hz, thirty-second notes. With tempo sync on, its hertz follow the host's tempo as the envelope's seconds do, so the chop stays in time. It is per voice and starts with each note, so the first chop falls on the beat.

```calmsynth
load "patches/fx/Noise Riser CL.calmsynth"
insert square free
rename "free VA1" stutter
voicing stutter per-voice
setting stutter retrigger "every note"
setting stutter "tempo sync" on
set stutter frequency 4
modulate stutter audio "voice sum" amplitude 0 1
modulate rise level stutter frequency 0 12
set "voice sum" dB -2
save "patches/fx/Stutter Riser CL.calmsynth"
```

### 6.3. Noise Downlifter

The same envelope made one-shot, with an attack of 5 milliseconds and a decay of 2 seconds to a sustain of 0, plays the riser backwards: it starts at the top, open and two octaves up, and falls in a bar to the bottom, whether the key is held or not. A downlifter comes after the drop, as the riser comes before it. The length macro moved the attack, which is now too short to matter, so it is removed and made again on the decay.

```calmsynth
load "patches/fx/Noise Riser CL.calmsynth"
setting rise mode one-shot
set rise attack 0.005
set rise decay 2
set rise sustain 0
remove length
insert macro free
rename "free macro1" length
modulate length value rise decay 0 6
set "voice sum" dB -1
save "patches/fx/Noise Downlifter CL.calmsynth"
```

### 6.4. Dark Riser

Pink noise, with less of the top in it, and a filter with no whistle and the tone taken an octave down and climbing only one: a rise that swells rather than screams, for a breakdown rather than a drop.

```calmsynth
load "patches/fx/Noise Riser CL.calmsynth"
setting noise1 colour pink
set filter Q 0.7
set tone pitch -12
set "pitch rise" maximum 12
set "voice sum" dB -2
save "patches/fx/Dark Riser CL.calmsynth"
```
