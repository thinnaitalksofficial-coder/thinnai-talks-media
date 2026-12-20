# y1e03 — spell check + gate 1 brief (அஞ்சல் அண்ணா E03 "ராத்திரி வந்த தந்தி", Stock P34, live Wed 30 Dec)
Files: jobs/y1e03/script.md (cast, place, shot table) and jobs/y1e03/voice.json (5 spoken lines).
Series so far: E01 jobs/y1e01/script.md + STATUS.md (letter for a mother who can't read; failed 6.93 on freshness),
E02 jobs/y1e02/script.md + STATUS.md (refused letter from an estranged brother; gate 1 8.37).

## Step A — Tamil spell check (one separate agent)
Every Tamil string in voice.json and the on-screen texts in script.md (hook "ராத்திரியில தந்தி… என்ன செய்தி? 😨",
CTA "உங்க வீட்டுக்கு வந்த மறக்க முடியாத தந்தி எது? 👇"). Spoken colloquial Tamil is intended; flag only real
misspellings, wrong doubling, or words Sarvam TTS may misread. Return PASS or exact fixes.

## Step B — gate 1 (3 separate judges, script + shot list only)
Score 0–10 assuming key shots t1, t3, t4 become real AI motion. Check: does the hook (frame 1 text + l1) stop a scroller
without giving away good/bad news; does the twist (twins, both girls) land by ~8–10 s; any slow stretch; freshness vs
E01/E02 (not "can't read", not "estranged brother") and common Tamil Shorts; is the 1990s telegram fear clear to young
viewers; ≤ 25 s; comment question parents want to answer; safety (no fire/lamps, no traffic, no readable text/logos).
Each judge returns: score, top 3 fixes. Pass = each judge ≥ 8.0.
