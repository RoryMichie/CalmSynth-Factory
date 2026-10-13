# 808 Rimshot

The TR-808's rimshot is two bridged-T resonances, at 455 and 1703 Hz, struck together by one short pulse and driven hard into a clipping stage, so that the two rings come out as a short, squared-off knock rather than two tones. It lasts barely 15 milliseconds. The clipping is the idea: two clean rings, an interval apart that is no chord, become one hard, woody click with a pitch, the sound of a stick across a rim. Here it is built from the starting patch and set against a recording of the machine.

## 1. Two rings struck together

As in the 808 Kick tutorial, the starting patch's oscillator becomes a mallet, the trigger pulse, and a resonator with a single mode is a bridged-T. The second resonator is inserted beside the first, so it too goes to the voice sum, and the pulse is connected into it. Read from the recording, the two ring at 455 and 1703 Hz, and both die within 20 milliseconds: 60 dB in 0.017 and 0.015 seconds. A hard pulse, 7900 Hz, strikes both with the same force.

```calmsynth
new "808 Rimshot.calmsynth"
replace WT1 mallet
rename mallet1 pulse
set pulse hardness 7900
insert resonator before "voice sum" audio
rename resonator1 "low ring"
setting "low ring" kind formula
setting "low ring" modes 1
setting "low ring" "key tracking" off
set "low ring" frequency 455
set "low ring" decay 0.017
insert resonator beside "low ring"
rename resonator1 "high ring"
connect pulse audio "high ring" audio
setting "high ring" kind formula
setting "high ring" modes 1
setting "high ring" "key tracking" off
set "high ring" frequency 1703
set "high ring" decay 0.015
```

## 2. Clipped

A soft clipper after both rings, driven 42 dB, turns their sum nearly into a square wave for as long as they ring. The recording has the clipping's mark: harmonics at 861 and 1316 Hz, twice and three times the lower ring, which the rings alone do not make. The rings' decays, the pulse's hardness, and the drive were fitted to the recording together, which brought the heard difference from 5.7 dB on average to 2.7; with section 2's second clipper, 2.8.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 saturation
set saturation drive 42
modulate note velocity "voice sum" dB -12 0
insert "soft clipper" before master audio
rename distortion1 limit
set limit drive 0
insert gain before master audio
rename gain1 output
set output dB -6.5
set "voice sum" dB 20
```

Clipped this hard, the rimshot comes out of the clipper at the same level however hard it is struck, so the note's velocity goes into the voice sum's dB, from -12 dB at the softest. A click this short stands far over its own loudness, so, as with the 808's snare and claps, a second soft clipper after the voice sum rounds off what comes near full scale and a gain after it keeps the output's peaks under -3 dB; the voice sum's dB sets how hard it is pushed, and the loudness.

## 3. Macros

Three macros: ring (macro 1), both rings lasting longer, from a click towards a short tone; drive, taken down, which lets the two rings through cleaner and softer; and pitch, both rings raised by up to half again.

```calmsynth
insert macro free
rename "free macro1" ring
modulate ring value "low ring" decay 0 0.08
modulate ring value "high ring" decay 0 0.06
modulate ring value "voice sum" dB 0 -4
insert macro free
rename "free macro1" drive
setting drive macro 2
modulate drive value saturation drive 0 -30
modulate drive value "voice sum" dB 0 8
insert macro free
rename "free macro1" pitch
setting pitch macro 3
modulate pitch value "low ring" frequency 0 228
rename mod7 "low ring pitch"
modulate pitch value "high ring" frequency 0 852
rename mod7 "high ring pitch"
save "patches/drum/808 Rimshot CL.calmsynth"
```

## 4. The family

### 4.1. 808 Clave

The 808's clave is the same circuit with one ring and no clipping: a pure tone at 2414 Hz that falls 6 dB every 10 milliseconds. The clipper is taken out, with the drive macro that turned it; both rings are tuned to 2414 Hz with the same decay, so they ring as one, and the pitch macro raises them both by the same 1207 Hz, half again, through the modulations named low ring pitch and high ring pitch. The pulse is softened to 3200 Hz, which was nearer the recording's slight thump.

```calmsynth
load "patches/drum/808 Rimshot CL.calmsynth"
remove saturation
remove drive
set "low ring pitch" maximum 1207
set "high ring pitch" maximum 1207
set "low ring" frequency 2414
set "high ring" frequency 2414
set "low ring" decay 0.082
set "high ring" decay 0.082
set pulse hardness 3200
set "voice sum" dB 32
save "patches/drum/808 Clave CL.calmsynth"
```
