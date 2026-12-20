# y4e03 — spell check + gate 1 brief (தாமரையின் தீர்ப்பு E03 "கருப்பு வட்டம்", Stock P32, live Sat 26 Dec)
Files: jobs/y4e03/script.md (premise, cast, shot table, lines) and jobs/y4e03/voice.json (the 7 spoken lines).
Series so far: E01 உப்புக் கால் (jobs/y4e01/script.md, episode check 8.37), E02 மல்லிகைக் குடை (jobs/y4e02/script.md, 8.67).

## Step A — Tamil spell check (one separate agent, e.g. sonnet)
Check every Tamil string in voice.json and the on-screen texts in script.md ("இந்தக் கன்னுக்குட்டி யாரோடது?",
"உங்க வீட்டுச் செல்லத்துக்கு என்ன பேரு?" and subtitles = the lines). Spoken village Tamil (colloquial) is intended;
flag only real misspellings, wrong sandhi (doubling), or words Sarvam TTS may misread. Return PASS or a list of exact fixes.

## Step B — gate 1 (3 separate judges, script + shot list only)
Score 0–10 assuming key shots s3/s4 (and maybe s1) become real AI motion. Check: does the hook (second 1, text + l1)
stop a scroller without giving away the clue; does the twist land by ~8–10 s; any slow stretch; is the clue fair
(visible before the reveal); freshness vs E01/E02 and common Tamil Shorts; adults not humiliated; ≤ 25 s; comment
question parents want to answer; safety (no vehicles/water/fire, animals treated kindly, no real names/brands).
Each judge returns: score, top 3 fixes. Pass = each judge ≥ 8.0.
