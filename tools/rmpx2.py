"""RMPx CL version 2: each layer a flow with voices of its own, its notes from an arpeggiator.

Version 1 built each layer three times: the voices, an octave-up copy of them for the
arpeggiator's octaves, and a mono path, with the arpeggiator a machine of functions telling each
voice when to open. Version 2 keeps the voices alone, in a flow with voices of its own (CalmSynth
docs/engine/voices.md, section 2.1), its note's notes cabled from CalmSynth's arpeggiator
(docs/modules/notes/arpeggiator.md), which plays the keys in the layer's range as they are held
when it is off. Mono/Poly and Portamento are the layer's polyphony and glide time, and Arp Mode
the arpeggiator's mode, exposed in the panel under their RMPx names; RMPx's Arp Octaves, Arp
Clock, and Step controls drive the arpeggiator's inputs. A key played again reuses its old voice,
and the layer's oscillators restart only at a first note, which a voice reused is not, so that
they run on as RMPx's do.

    python tools/rmpx2.py <patch.calmsynth> [<out.calmsynth>]

The patch is format 8 (calmsynth migrate brings an older one there), holding the RMPx flow, as a
converted program or as a patch the flow is inserted into. It is changed in place unless an out
file is named. A layer a program left out is passed over.
"""

import json
import sys

# RMPx's Arp Mode options, by their choice from 1, as the arpeggiator's modes.
MODES = [
    "off",
    "forward",
    "back",
    "forward and back",
    "back and forward",
    "forward and back, ends twice",
    "back and forward, ends twice",
]


def convert(doc):
    modules = doc["modules"]
    by_name = {m["name"]: m for m in modules}
    connections = doc["connections"]
    note = next((m for m in modules if m["kind"] == "note" and "flow" not in m), None)
    for layer in (1, 2):
        if f"rx l{layer} p env" in by_name:
            convert_layer(doc, layer, by_name, note)
            by_name = {m["name"]: m for m in doc["modules"]}
    flow = by_name.get("RMPx")
    if flow is not None:
        flow["settings"]["version"] = 2
    return doc


def rest(by_name, name, part, default):
    module = by_name.get(name)
    return module["rests"].get(part, default) if module else default


def convert_layer(doc, layer, by_name, note):
    l = f"rx l{layer}"
    modules, connections = doc["modules"], doc["connections"]

    # What the old controls said.
    mode = int(rest(by_name, f"{l} arp mode", "choice", 1.0))
    mono = rest(by_name, f"{l} mono poly", "choice", 2.0) == 1.0
    legato = rest(by_name, f"{l} retrigger", "choice", 1.0) == 2.0
    portamento = rest(by_name, f"{l} portamento", "value", 0.0)
    # The controls the exposed ones replace; the arpeggiator's octaves, clock, divide, and steps
    # stay as RMPx has them, driving its inputs, the clock halving the steps' rate as RMPx's does.
    old_controls = {name: by_name[name] for name in [f"{l} arp mode", f"{l} mono poly", f"{l} portamento"] if name in by_name}
    kept = {f"{l} arp divide", f"{l} arp divide hz", f"{l} arp hz", f"{l} arp gate", f"{l} arp octaves"}
    kept |= {f"{l} arp step {k}" for k in range(1, 17)}

    # What goes: the octave copy, the mono path and its glide, the old arpeggiator's machine but
    # its divide control and the map from it, the key range's gate, the legato control, and the
    # controls replaced by exposed ones.
    def goes(name):
        if name in old_controls or name == f"{l} retrigger":
            return True
        if name in kept:
            return False
        for part in ("u ", "m ", "arp "):
            if name.startswith(f"{l} {part}"):
                return True
        return name in {
            f"{l} glide", f"{l} glide hz", f"{l} mono out",
            f"{l} above lo", f"{l} below hi", f"{l} in range a", f"{l} in range", f"{l} gate",
        }

    # Where the old arpeggiator opened each voice: every input its "own open" reached, by a
    # modulation from 0 to 1, which the layer's note's gate reaches in its place.
    names = {m["name"]: m for m in modules}
    opened = []
    for c in connections:
        if c["from"][0] == f"{l} arp own open":
            modulation = names[c["to"][0]]
            assert modulation["kind"] == "modulation" and modulation["rests"].get("minimum") == 0.0 and modulation["rests"].get("maximum") == 1.0
            for into in connections:
                if into["from"][0] == modulation["name"]:
                    opened.append((into["to"][0], into["to"][1], into["combines"]))
    gone = {m["name"] for m in modules if goes(m["name"])}
    # A modulation left with nothing to bring, or nowhere to take it, goes too, again and again.
    while True:
        kept = [c for c in connections if c["from"][0] not in gone and c["to"][0] not in gone]
        names = {m["name"]: m for m in modules}
        more = set()
        for m in modules:
            if m["kind"] != "modulation" or m["name"] in gone:
                continue
            fed = any(c["to"][0] == m["name"] and c["to"][1] == "signal" for c in kept)
            feeds = any(c["from"][0] == m["name"] for c in kept)
            if not fed or not feeds:
                more.add(m["name"])
        if not more:
            break
        gone |= more
    modules[:] = [m for m in modules if m["name"] not in gone]
    connections[:] = [c for c in connections if c["from"][0] not in gone and c["to"][0] not in gone]
    by_name = {m["name"]: m for m in modules}

    # The layer: a flow with voices of its own, and its note.
    layer_flow = f"{l} layer"
    modules.append({
        "kind": "flow",
        "name": layer_flow,
        "voicing": "global",
        "settings": {"description": f"Layer {layer}'s voices, playing its arpeggiator's notes.", "file": "", "version": 0, "voicing": "its own voices"},
        "rests": {},
        "flow": "RMPx",
    })
    settings = dict(note["settings"]) if note else {}
    settings.update({
        "polyphony": ("mono with glide" if legato else "mono retriggering") if mono else "16 voices",
        "glide by": "time",
        "glide time": max(0.00245 * 2 ** portamento, 0.0001),
        "glide halfway": 0.8,
        "glide always": True,
        # RMPx has a voice for each key, opened again at its next note.
        "reuse old voice if key is played again": True,
        "random seed": settings.get("random seed", "by time"),
    })
    layer_note = f"{l} note"
    modules.append({
        "kind": "note",
        "name": layer_note,
        "voicing": "per_voice",
        "settings": settings,
        "rests": {"gate in": 0.0, "pitch in": 0.0, "pressure in": 0.0, "velocity in": 0.0},
        "flow": layer_flow,
    })

    # The arpeggiator, as the old controls set it; its range and step length from the layer's.
    arp = f"{l} arpeggiator"
    arp_settings = {
        "mode": MODES[min(max(mode, 1), 7) - 1],
        "timing": "from the first key",
        "keys sound until played": True,
        "notes at once": 16,
    }
    arp_rests = {"step length": 0.0, "note length": 0.25, "lowest key": 69.0, "highest key": 69.0, "octaves": 0.0, "pattern": 0.0}
    for k in range(1, 17):
        arp_rests[f"step {k}"] = 0.0
    modules.append({
        "kind": "arpeggiator",
        "name": arp,
        "voicing": "per_input_note",
        "settings": arp_settings,
        "rests": arp_rests,
        "flow": "RMPx",
    })
    step = f"{l} arp step beats"
    modules.append({
        "kind": "function",
        "name": step,
        "voicing": "global",
        "settings": {"formula": "2 / max(x, 0.001)", "memory": "off", "range": "any"},
        "rests": {"reset": 0.0, "x": 0.0},
        "flow": "RMPx",
    })

    def connect(a, ap, b, bp, combines="adds"):
        connections.append({"from": [a, ap], "to": [b, bp], "delayed": False, "combines": combines})

    if f"{l} arp hz" in by_name:
        # The clock's rate at 120 a minute, two a second for each step a beat.
        connect(f"{l} arp hz", "audio", step, "x")
    if f"{l} arp octaves" in by_name:
        connect(f"{l} arp octaves", "choice", arp, "octaves")
    if f"{l} arp gate" in by_name:
        connect(f"{l} arp gate", "option 2", arp, "pattern")
    for k in range(1, 17):
        if f"{l} arp step {k}" in by_name:
            connect(f"{l} arp step {k}", "option 2", arp, f"step {k}")
    connect(step, "out", arp, "step length")
    for key, port in ((f"{l} lo key", "lowest key"), (f"{l} hi key", "highest key")):
        if key in by_name:
            connect(key, "out", arp, port)
    for out, into in (("pitch", "pitch in"), ("gate", "gate in"), ("velocity", "velocity in")):
        connect(arp, out, layer_note, into)

    # The voices, into the layer; with them every modulation that reaches only them.
    moving = {m["name"] for m in modules if m["name"].startswith(f"{l} p ")}
    moving |= {n for n in (f"{l} volts", f"{l} bend", f"{l} volts b", f"{l} poly out") if n in by_name}
    while True:
        more = set()
        for m in modules:
            if m["kind"] != "modulation" or m["name"] in moving:
                continue
            targets = [c["to"][0] for c in connections if c["from"][0] == m["name"]]
            if targets and all(t in moving for t in targets):
                more.add(m["name"])
        if not more:
            break
        moving |= more
    for m in modules:
        if m["name"] in moving:
            m["flow"] = layer_flow
            # RMPx opens a held key's voice again without restarting its oscillators; a voice
            # reused is no first note, so restarting at a first note runs on through it.
            if m["kind"] == "wavetable oscillator" and m["settings"].get("retrigger") == "every note":
                m["settings"]["retrigger"] = "first note"
    # A modulation from the patch's note into these and elsewhere too, such as the other layer,
    # is copied for the layer, so that each voice hears its own note through it.
    if note:
        names = {m["name"]: m for m in modules}
        from_note = {
            c["to"][0]
            for c in connections
            if c["from"][0] == note["name"] and c["to"][1] == "signal" and names[c["to"][0]]["kind"] == "modulation"
        }
        for c in list(connections):
            shared = c["from"][0]
            if c["to"][0] in moving and shared in from_note and shared not in moving:
                copy = f"{shared} {l}"
                if copy not in names:
                    made = json.loads(json.dumps(names[shared]))
                    made["name"], made["flow"] = copy, layer_flow
                    modules.append(made)
                    names[copy] = made
                    moving.add(copy)
                    for into in [i for i in connections if i["to"][0] == shared]:
                        connections.append({**into, "from": list(into["from"]), "to": [copy, into["to"][1]]})
                c["from"] = [copy, c["from"][1]]
    # What they heard of the patch's note, they hear of the layer's.
    for c in connections:
        if note and c["from"][0] == note["name"] and c["to"][0] in moving:
            c["from"][0] = layer_note
    # They open with the layer's note.
    for target, port, combines in opened:
        if target in by_name:
            connect(layer_note, "gate", target, port, combines)
    # Poly or mono is the layer's polyphony now: its voices are always heard.
    if f"{l} poly out" in by_name:
        by_name[f"{l} poly out"]["rests"]["amplitude"] = 1.0

    # The panel: the exposed controls in place of the old, by the same names and labels.
    def exposed(name, label, category, exposes, part, description):
        modules.append({
            "kind": "control",
            "name": name,
            "voicing": "follow",
            "settings": {
                "category": category, "description": description, "exposes": exposes, "label": label,
                "part": part, "shown by": "", "shown on": "", "type": "exposed",
            },
            "rests": {},
            "flow": "RMPx",
        })

    play, arpeggiator = f"Layer {layer} Play", f"Layer {layer} Arpeggiator"
    exposed(f"{l} mono poly", "Mono/Poly", play, layer_note, "polyphony",
            "How many notes the layer plays at once: mono with glide plays the last key held legato, gliding; mono retriggering starts each note afresh; or so many voices.")
    exposed(f"{l} portamento", "Portamento", play, layer_note, "glide time",
            "How long a mono glide takes, in seconds.")
    exposed(f"{l} arp mode", "Arp Mode", arpeggiator, arp, "mode",
            "The arpeggiator: the keys held, in the order played, then again an octave up for each octave; forward, back, or there and back, the ends twice or once. Off plays the keys as they are.")



def main():
    path = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else path
    with open(path, encoding="utf-8") as f:
        doc = json.load(f)
    convert(doc)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main()
