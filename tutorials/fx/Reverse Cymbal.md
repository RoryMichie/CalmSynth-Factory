# Reverse Cymbal

A crash cymbal played backwards is the swell that sucks into a downbeat: it starts from nothing, rises slowly, then faster, and stops dead where the crash would have been struck. Two ideas make it. A cymbal's sound is a dense cloud of inharmonic partials, which two FM operators at fixed, unrelated frequencies, with heavy feedback, give as a metallic hiss. And a cymbal decays exponentially, so its reverse rises exponentially: an attack whose halfway is low, so the level is still quiet halfway through and climbs steeply at the end.

## 1. Metal from two operators

Replace the starting oscillator, WT1, with the classic FM kit and make both operators fixed, so the cymbal sounds the same whatever key is played: operator 1 at 587 Hz and operator 2 at 1349 Hz, a ratio of 2.3 that lines up with no harmonic series. Operator 2 drives operator 1 with an index of 12 radians, which spreads sidebands across the whole spectrum, and its feedback of 2 radians turns its own sine to noise, so the sidebands smear into a hiss with a metallic grain. A high pass at 2500 Hz takes away the body below a cymbal's sizzle, and a low pass at 9000 Hz takes off the glassy top that FM spreads up to 20 kHz, where a cymbal has less: it brings the centre of the spectrum down from 13 kHz to about 6.5.

```calmsynth
new "Reverse Cymbal.calmsynth"
replace WT1 "classic fm"
setting FM1 "operator 1 fixed" on
setting FM1 "operator 2 fixed" on
set FM1 "operator 1 frequency" 587
set FM1 "operator 2 frequency" 1349
set FM1 "operator 2 index" 12
set FM1 "operator 2 feedback" 2
insert "high pass" before "voice sum" audio
rename filter1 filter
set filter cutoff 2500
insert "low pass" before "voice sum" audio
rename filter1 tone
set tone cutoff 9000
```

## 2. The reversed decay

An envelope on the voice sum's amplitude, with tempo sync on and an attack of 2 seconds: a bar at any tempo. The attack's halfway of 0.1 is its level halfway through, so it is 20 dB down at the half bar and does most of its rising in the last quarter, as a cymbal's decay does most of its falling in its first. With no decay and a sustain of 1 it holds the top while the key is held, and its release of 5 milliseconds cuts it off when the key comes up: the player holds the key for the bar and lets go on the downbeat, the moment the crash would have been struck.

```calmsynth
insert envelope free
rename "free env1" swell
modulate swell level "voice sum" amplitude 0 1
setting swell "tempo sync" on
set swell attack 2
set swell "attack halfway" 0.1
set swell decay 0
set swell sustain 1
set swell release 0.005
```

Measured, the level is 31 dB below its peak at half a second, 19 dB at one second, and 9 dB at one and a half.

## 3. Space

A reverb after the voice sum with a mix of 0.15 and a decay of 2 seconds lets a little of the swell hang after the cut, as a reversed reverb's tail would lead into it.

```calmsynth
insert reverb before master audio
rename reverb1 space
set space mix 0.15
set space decay 2
set "voice sum" dB 8
```

## 4. Macros

Length adds up to 6 seconds to the attack, from one bar to four. Shine adds up to 11000 Hz to the low pass, opening it to 20 kHz for the glassy top of a splash cymbal, and takes 4 dB off the voice sum, as the open top is louder. Space amount adds up to 0.35 to the reverb's mix.

```calmsynth
insert macro free
rename "free macro1" length
modulate length value swell attack 0 6
insert macro free
rename "free macro1" shine
setting shine macro 2
modulate shine value tone cutoff 0 11000
modulate shine value "voice sum" dB 0 -4
insert macro free
rename "free macro1" "space amount"
setting "space amount" macro 3
modulate "space amount" value space mix 0 0.35
save "patches/fx/Reverse Cymbal CL.calmsynth"
```

## 5. The family

Each of these starts from Reverse Cymbal and changes one thing or a few.

### 5.1. Reverse Cymbal Beat

The attack at half a second, a beat: the quick suck into a downbeat that a producer drops before every fourth bar. The length macro is made again with a quarter of the reach, from one beat to four.

```calmsynth
load "patches/fx/Reverse Cymbal CL.calmsynth"
set swell attack 0.5
remove length
insert macro free
rename "free macro1" length
modulate length value swell attack 0 1.5
set "voice sum" dB 8.5
save "patches/fx/Reverse Cymbal Beat CL.calmsynth"
```

### 5.2. Reverse Gong

The operators two octaves and more lower, at 110 and 253 Hz, the index at 8 and the feedback at 0.8, the high pass at 80 Hz and the low pass at 3000: a dark, booming metal swelling over two bars. A gong rings longer and falls more evenly than a cymbal, so its reverse rises earlier, with a halfway of 0.3.

```calmsynth
load "patches/fx/Reverse Cymbal CL.calmsynth"
set FM1 "operator 1 frequency" 110
set FM1 "operator 2 frequency" 253
set FM1 "operator 2 index" 8
set FM1 "operator 2 feedback" 0.8
set filter cutoff 80
set swell attack 4
set tone cutoff 3000
set swell "attack halfway" 0.3
set "voice sum" dB 6.5
save "patches/fx/Reverse Gong CL.calmsynth"
```
