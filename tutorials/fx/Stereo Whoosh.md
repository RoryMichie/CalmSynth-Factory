# Stereo Whoosh

A whoosh is something passing by: it comes up out of nothing, peaks as it passes, and falls away, while it crosses from one side to the other. In sound that is noise through a band pass whose centre rises and falls with the level, so the passing is heard as a vowel of air going up and coming down, and a pan moving across the whole time. Two envelopes of different shapes carry it: one up and down for the level and the band, one straight across for the place.

## 1. Noise through a band pass

Replace the starting oscillator, WT1, with white noise, which is stereo, each side its own noise, so that the pan has two sides to move between. Put a band pass before the voice sum's audio with a Q of 2, narrow enough to be heard as a pitch of air rather than as hiss. Its cutoff rests at 0; the next step gives it all its hertz.

```calmsynth
new "Stereo Whoosh.calmsynth"
replace WT1 "white noise"
insert "band pass" before "voice sum" audio
rename filter1 band
set band cutoff 0
set band Q 2
```

## 2. The swell

An envelope, one-shot so a tap plays the whole whoosh, rises over 1 second and falls over 1 second to nothing, with tempo sync on: a bar at any tempo, peaking on its third beat. Both stages are straight lines in amplitude, which the ear hears as a quick rise out of nothing, a broad middle, and a long fade.

The swell multiplies the voice sum's amplitude, and through a function moves the band's centre by octaves: 200 times 2 to the power of 6 x, which is 200 Hz at either end and 12.8 kHz at the peak, six octaves of travel, each tenth of the swell the same musical distance. Modulated into the cutoff by the function's own lowest and highest, its numbers pass straight through; rename that modulation "band range", as a variation changes it.

```calmsynth
insert envelope free
rename "free env1" swell
modulate swell level "voice sum" amplitude 0 1
setting swell mode one-shot
setting swell "tempo sync" on
set swell attack 1
set swell decay 1
set swell sustain 0
insert function free
rename "free fn1" sweep
setting sweep formula "200 * 2 ^ (6 * x)"
modulate swell level sweep x 0 1
modulate sweep out band cutoff 200 12800
rename mod3 "band range"
```

## 3. The pass

A pan after the band moves the sound from one side to the other. It is a balance: at -1 the left alone is heard, at 1 the right. An MSEG draws the crossing, inserted free and made per voice, starting on every note, one-shot and synced: two points, from -1 to 1 over 2 seconds, the swell's whole bar, in a straight line. Into the pan from -0.8 to 0.8, it starts mostly left and ends mostly right, passing the middle at the swell's peak.

```calmsynth
insert pan before "voice sum" audio
rename pan1 place
insert mseg free
rename "free MSEG1" pass
voicing pass per-voice
setting pass retrigger "every note"
setting pass mode oneshot
setting pass "tempo sync" on
set pass "point 1 start" -1
set pass "point 1 length" 2
set pass "point 2 start" 1
modulate pass audio place pan -0.8 0.8
rename mod3 "pass width"
```

## 4. Space

A reverb after the voice sum, with a mix of 0.2 and a decay of 2.5 seconds, lets the whoosh trail into a room.

```calmsynth
insert reverb before master audio
rename reverb1 space
set space mix 0.2
set "voice sum" dB 9
```

## 5. Macros

Length adds up to 2 seconds to each half of the swell and 4 to the pass, so the whoosh runs from one bar to three. Focus adds up to 6 to the band's Q, narrowing the whoosh from air to a whistle; a narrower band passes less noise, so the same macro adds up to 2.5 dB to the voice sum, making up half of what is lost. Space amount adds up to 0.35 to the reverb's mix.

```calmsynth
insert macro free
rename "free macro1" length
modulate length value swell attack 0 2
modulate length value swell decay 0 2
modulate length value pass "point 1 length" 0 4
insert macro free
rename "free macro1" focus
setting focus macro 2
modulate focus value band Q 0 6
modulate focus value "voice sum" dB 0 2.5
insert macro free
rename "free macro1" "space amount"
setting "space amount" macro 3
modulate "space amount" value space mix 0 0.35
modulate "space amount" value "voice sum" dB 0 -1.5
save "patches/fx/Stereo Whoosh CL.calmsynth"
```

## 6. The family

Each of these starts from Stereo Whoosh and changes one thing or a few.

### 6.1. Fast Whoosh

The swell in a quarter of a second each way and the pass in half a second: a beat-long swipe for a transition. The length macro is made again with a quarter of the reach, from one beat to four.

```calmsynth
load "patches/fx/Stereo Whoosh CL.calmsynth"
set swell attack 0.25
set swell decay 0.25
set pass "point 1 length" 0.5
remove length
insert macro free
rename "free macro1" length
modulate length value swell attack 0 0.75
modulate length value swell decay 0 0.75
modulate length value pass "point 1 length" 0 1.5
set "voice sum" dB 9.5
save "patches/fx/Fast Whoosh CL.calmsynth"
```

### 6.2. Dark Whoosh

Pink noise, which falls 3 dB an octave, through a band half as narrow and swept five octaves lower, from 100 Hz to 3.2 kHz, by the function and its modulation, renamed band range in step 2: the rush of a big slow thing going by, wind more than air.

```calmsynth
load "patches/fx/Stereo Whoosh CL.calmsynth"
setting noise1 colour pink
set band Q 1
setting sweep formula "100 * 2 ^ (5 * x)"
set "band range" minimum 100
set "band range" maximum 3200
set "voice sum" dB 10
save "patches/fx/Dark Whoosh CL.calmsynth"
```

### 6.3. Whoosh Up

The swell made a riser into a cut: gated, so it follows the key, with the attack the whole bar, a sustain of 1, and the release at 5 milliseconds. The whoosh climbs to its peak over the bar, holds there while the key is held, and stops dead when it comes up: the swipe before a drop. The pass lasts the bar, so it reaches the right as the climb peaks.

```calmsynth
load "patches/fx/Stereo Whoosh CL.calmsynth"
setting swell mode gated
set swell attack 2
set swell decay 0
set swell sustain 1
set swell release 0.005
set "voice sum" dB 10
save "patches/fx/Whoosh Up CL.calmsynth"
```
