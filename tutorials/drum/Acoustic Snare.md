# Acoustic Snare

A snare drum is two skins on a shallow shell, with a set of wires stretched across the bottom skin. The top skin, struck by the stick, gives the drum's note, a little under 200 Hz, and its crowd of higher modes. The wires are the snare's own sound: the bottom skin, shaken by the air inside the shell, throws them against itself, and they rattle as long as it moves. So the rattle is a noise, but a noise whose loudness follows the skin's. Here the top skin is a resonator of the membrane kind, the wires a white noise through a band pass, and a level follower listening to the skin sets how loud the wires are from moment to moment.

## 1. A stick on a skin

The starting patch's oscillator, WT1, becomes a mallet, the stick, and a resonator goes after it, the skin. A hardness of 4000 Hz is a wooden stick tip: in touch with the skin for a quarter of a millisecond. A tenth of its blow is noise, the crack of wood on plastic, and its dynamics of 18 dB is how much softer a ghost note is than a full stroke.

```calmsynth
new "Acoustic Snare.calmsynth"
replace WT1 mallet
rename mallet1 stick
set stick hardness 4000
set stick noise 0.1
set stick dynamics 18
insert resonator before "voice sum" audio
rename resonator1 head
setting head kind membrane
setting head modes 96
setting head "key tracking" off
set head frequency 190
set head decay 0.35
set head "top decay" 0.06
set head "strike point" 0.4
set head "pickup point" 0.3
setting head "level formula" "1 / sqrt(n)"
```

With key tracking off the skin is at 190 Hz on every key. The 96 modes of a membrane reach past 2 kHz, crowding ever closer, which is the snare's ring above its note. The stick lands 0.4 of the way from the centre to the rim, where a drummer plays, sounding most of the modes.

## 2. The wires

A white noise is the rattle of the wires. It is inserted free and wired by hand: through a band pass round 5 kHz with a low Q of 0.5, so it is a broad hiss with its lowest and highest octaves taken off, into the voice sum. A gain inserted before the band pass is where the wires' loudness is set.

```calmsynth
insert "white noise" free
rename "free noise1" wires
insert "band pass" free
rename "free filter1" "wire tone"
connect wires audio "wire tone" audio
connect "wire tone" audio "voice sum" audio
insert gain before "wire tone" audio
rename gain1 "wire level"
set "wire tone" cutoff 5000
set "wire tone" Q 0.5
```

As it stands the noise hisses for as long as the voice sounds. A level follower listening to the skin gives out how loud the skin is, rising in its attack of 0.15 milliseconds and falling in its release of 30 milliseconds. Both are time constants, the time to get 63 percent of the way, so the level is all but there in about seven times as long: a millisecond up, and a fifth of a second down. Modulated onto the wire level's amplitude, whose connections multiply, it turns the noise up the moment the stick lands and lets it die as the skin dies, so the wires are gated by the membrane, as on the drum. A soft stroke moves the skin less and the wires less, so a ghost note is a whisper of rattle.

```calmsynth
insert "level follower" free
rename "free level follower1" "wire drive"
connect head audio "wire drive" audio
set "wire drive" attack 0.00015
set "wire drive" release 0.03
modulate "wire drive" level "wire level" amplitude 0 1
```

## 3. Drive and a room

A soft clipper before the voice sum takes the skin and the wires together and rounds the crack's first peak, so the patch can stand as loud as the others, and as its output cannot pass full scale, the voice sum's dB after it sets the loudness and the highest peak at once. A snare is one drum, so the patch is mono with retriggering: each stroke lands on the skin as the last left it. A room after the voice sum gives the snare the space it is nearly always heard in.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 drive
set drive drive 15
set "voice sum" dB 5.5
mono retrigger
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 0.9
set room mix 0.1
```

## 4. Macros

Snares is the throw of the snare's strainer: up from the patch as built, it turns the wires up by as much as 9 dB, from a drum with its wires slack to one that is all rattle. Ring lengthens the skin's decay, and with it the wires', which follow it. Tuning is a macro whose range runs from -1 to 1 and rests in its middle, moving the skin 40 Hz either way. Room brings the room up and lengthens it.

```calmsynth
insert macro free
rename "free macro1" snares
modulate snares value "wire level" dB 0 9
modulate snares value "voice sum" dB 0 -3
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value head decay 0 0.6
modulate ring value "voice sum" dB 0 -2
insert macro free
rename "free macro1" tuning
setting tuning macro 3
setting tuning range -- "-1 to 1"
modulate tuning value head frequency -40 40
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 4
modulate "room amount" value room mix 0 0.3
modulate "room amount" value room decay 0 1.2
modulate "room amount" value "voice sum" dB 0 -3
save "patches/drum/Acoustic Snare CL.calmsynth"
```

## 5. The family

Each starts from Acoustic Snare and changes the drum, the stick, or the wires.

### 5.1. Piccolo Snare

A shallow snare tuned high and tight, with its wires brighter: 300 Hz, a shorter ring, the wires' band moved up to 7 kHz, and a harder stick.

```calmsynth
load "patches/drum/Acoustic Snare CL.calmsynth"
set head frequency 300
set head decay 0.25
set "wire tone" cutoff 7000
set stick hardness 6000
save "patches/drum/Piccolo Snare CL.calmsynth"
```

### 5.2. Timbale

The timbale is a single skin on an open metal shell with no wires, tuned high and left to ring: the wires turned all the way down, the skin up to 420 Hz and ringing for a second, its upper modes ringing longer too, as nothing damps them.

```calmsynth
load "patches/drum/Acoustic Snare CL.calmsynth"
set "wire level" dB -60
set head frequency 420
set head decay 1
set head "top decay" 0.25
save "patches/drum/Timbale CL.calmsynth"
```

### 5.3. Brush Snare

A wire brush in place of the stick. The brush is many soft wires landing one after another, which the mallet gives as a soft blow that is all noise and bounces: a hardness of 800 Hz, its whole blow noise, and bounces a fortieth of a second apart, each keeping 0.7 of the last. The skin rings less under the brush, and the wires, rung by every bounce, are turned up. A brush stroke is soft, so the clipper is driven harder to bring it up to the others' loudness.

```calmsynth
load "patches/drum/Acoustic Snare CL.calmsynth"
set stick hardness 800
set stick noise 1
set stick "bounce time" 0.025
set stick bounciness 0.7
set head decay 0.2
set "wire level" dB 6
set drive drive 23
set "voice sum" dB 5
save "patches/drum/Brush Snare CL.calmsynth"
```

### 5.4. Cajon

The cajón is a wooden box played with the hands, with snare wires behind its front panel. Its front is a plate rather than a skin, whose modes are spread unevenly, and it is low, near 95 Hz; the hand is soft, and the wires are darker and quieter than a snare drum's. A low, soft thump carries less loudness than a crack, so the clipper is driven harder.

```calmsynth
load "patches/drum/Acoustic Snare CL.calmsynth"
setting head kind plate
set head frequency 95
set head decay 0.3
set head "top decay" 0.05
set stick hardness 1200
set stick noise 0.05
set "wire tone" cutoff 3000
set "wire level" dB -6
set drive drive 30
save "patches/drum/Cajon CL.calmsynth"
```
