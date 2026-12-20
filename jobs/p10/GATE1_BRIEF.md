# Spell check + GATE 1 brief — 4 jobs (p09, valu06, malar02, p10), 20 Dec 2026

Run these as SEPARATE agents that did not write the work. Give them only the files below, not the writer's opinion.
Files (same content also pushed to main under jobs/<job>/):
- p09  (பாட்டியின் விடுகதை #5 தோசை):    /home/claude/wt/p09/jobs/p09/script.md + voice.json
- p10  (பாட்டியின் விடுகதை #6 செருப்பு): /home/claude/wt/p10/jobs/p10/script.md + voice.json
- valu06 (வாலு பூனை E06, heart twist):  /home/claude/wt/valu06/jobs/valu06/script.md + voice.json
- malar02 (மலர் துப்பறியும் கதை #2):   /home/claude/wt/malar02/jobs/malar02/script.md + voice.json
Context for judges (read-only): earlier episodes jobs/p07/STATUS.md (riddle #4 lessons), jobs/malar01/script.md, jobs/p17/script.md, jobs/p24/script.md, jobs/valu05/script.md (E05, being made now).

## Step A — Tamil spell check (1 agent, model sonnet)
For each job: check every Tamil word in voice.json lines and every on-screen text in script.md (TOP / SUB / cards) for spelling, natural spoken Tamil (colloquial is intended), and that voice.json text = script "Lines" text.
Riddle check (p09, p10): is the riddle spelled right, fair and solvable for 7–9 year old Tamil kids, and does the two-step split (clue 1 → wrong guess → clue 2 → answer) stay fair? Is the wrong guess a fair fit to clue 1?
Output per job: PASS, or a list "wrong → right" with reason.

## Step B — GATE 1 (3 separate judges per job, model haiku or sonnet; assume the marked KEY MOTION shots really move)
Rules: ≤ 25 s; hook by 2 s that does NOT give away the answer/twist; answer/twist by ~10 s; no slow still stretch; comment question parents want to answer; safety (nobody near fire/water/vehicles/heights, pet rule: Valu never eats or wears human/salty food, keeps only his red collar + brass bell; no adult accused in Malar detective; no readable text/brands).
- Judge 1 HOOK + PACING: first 3 s, motion, time to answer, dead spots, end question, loop.
- Judge 2 FRESHNESS + STORY: vs earlier episodes of the same series (riddle #4 lessons: same Paati–kids frame felt repetitive, riddle too guessable; Valu: not snacks/footprints/water bowl/weather/lost glasses/socks; Malar E01 = night shadow/broom timing clue); is the twist/answer surprising yet fair; kid + parent appeal; p10 must feel different in shape from p09.
- Judge 3 SAFETY + CRAFT: safety gate (PASS/FAIL), producibility with stills + max 3–4 clips, continuity risks, picture conditions.
Each judge: score /10 for each job + the top 3 fixes. Pass = each of the 3 judges ≥ 8.0 for that job.
