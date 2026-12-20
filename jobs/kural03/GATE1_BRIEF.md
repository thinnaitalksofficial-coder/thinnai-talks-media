# kural03 — spell check + kural text check + gate 1 brief (குறள் கதை E03 "பல் தேய்க்கிற நோயாளி", Stock P33, live Mon 28 Dec)
Files: jobs/kural03/script.md (kural, cast, place, shot table) and jobs/kural03/voice.json (5 spoken lines).
Series so far: E01 jobs/kural01/script.md (kural 314, posted), E02 jobs/kural02/script.md + STATUS.md (kural 102, failed
episode check 7.9: "humble helper honoured" felt familiar, payoff ~15 s).

## Step A — Tamil spell check (one separate agent)
Every Tamil string in voice.json and the on-screen texts in script.md (hook text, chip "குறள் எண் 423", kural card,
meaning, CTA "உங்களுக்கும் இப்படி ஒரு போன் வந்திருக்கா? 👇"). Spoken colloquial Tamil is intended; flag only real
misspellings, wrong doubling (sandhi) or words Sarvam TTS may misread. Return PASS or exact fixes.

## Step A2 — kural text check (separate from A)
Compare the kural text in script.md AND in voice.json l5 with the standard Thirukkural 423 (அதிகாரம் 43 அறிவுடைமை):
  எப்பொருள் யார்யார்வாய்க் கேட்பினும் அப்பொருள்
  மெய்ப்பொருள் காண்ப தறிவு.
from your own knowledge of the standard text (Parimelazhagar edition / project madurai). Check the number 423 and the
adhikaram, and that the meaning line is faithful. Return EXACT or the diffs.

## Step B — gate 1 (3 separate judges, script + shot list only)
Score 0–10 assuming key shots k1, k3, k4 become real AI motion. Check: does the hook (frame 1 text + l1) stop a scroller
as a DILEMMA without giving the twist away; does the twist (grandson walks out brushing his teeth) land by ~6–8 s and the
punch line by ~10 s; any slow stretch (the kural ending is ~10 s — too long?); freshness vs E01/E02 and common Tamil
Shorts (scam-call stories); does the kural fit the story; ≤ 25 s; comment question parents want to answer; safety
(nothing to copy, no real brands/banks/apps, phone screen unreadable). Each judge returns: score, top 3 fixes.
Pass = each judge ≥ 8.0.
