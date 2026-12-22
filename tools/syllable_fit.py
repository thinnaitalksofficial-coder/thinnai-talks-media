#!/usr/bin/env python3
"""Check that each voice line fits its timed slot.

Usage: python3 tools/syllable_fit.py jobs/<id>/voice.json [more voice.json ...]

Counts Tamil syllables (aksharas): a standalone vowel = 1, a consonant with a
vowel sign or the inherent 'a' = 1, a consonant with pulli (virama) = 0.5,
aytham = 0.5. Latin words count ~1 per vowel group. Needed seconds =
syllables / 6.5 + 0.15 s for every internal pause mark (, . ! ? … -).
Each line in voice.json should carry "slot_s" (seconds of picture time the
line must fit inside). Exit code 1 if any line does not fit.
"""
import json, re, sys

RATE = 6.5
PAUSE = 0.15
VIRAMA = "\u0bcd"


def syllables(text):
    s, i, n = 0.0, 0, len(text)
    while i < n:
        c = text[i]
        o = ord(c)
        if 0x0B85 <= o <= 0x0B94:          # independent vowel
            s += 1
        elif 0x0B95 <= o <= 0x0BB9:        # consonant
            if i + 1 < n and text[i + 1] == VIRAMA:
                s += 0.5
                i += 1
            else:
                s += 1
        elif c == "\u0b83":                 # aytham
            s += 0.5
        i += 1
    latin = re.findall(r"[A-Za-z]+", text)
    for w in latin:
        s += max(1, len(re.findall(r"[aeiouyAEIOUY]+", w)))
    return s


def pauses(text):
    t = text.strip()
    t = re.sub(r"[\s.,!?…\-–]+$", "", t)    # final mark is not a pause inside the slot
    return len(re.findall(r"…|\.\.\.|[,.!?\-–]", t))


def needed(text):
    return syllables(text) / RATE + PAUSE * pauses(text)


def main(paths):
    bad = 0
    for p in paths:
        cfg = json.load(open(p))
        print(f"== {p}")
        print(f"{'id':5} {'who':6} {'syl':>5} {'need s':>6} {'slot s':>6} {'margin':>6}  fit")
        for l in cfg["lines"]:
            syl = syllables(l["text"])
            need = needed(l["text"])
            slot = l.get("slot_s")
            if slot is None:
                print(f"{l['id']:5} {l['who']:6} {syl:5.1f} {need:6.2f} {'—':>6} {'—':>6}  NO SLOT")
                bad += 1
                continue
            m = slot - need
            ok = m >= 0
            bad += 0 if ok else 1
            print(f"{l['id']:5} {l['who']:6} {syl:5.1f} {need:6.2f} {slot:6.2f} {m:+6.2f}  {'OK' if ok else 'TOO LONG'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
