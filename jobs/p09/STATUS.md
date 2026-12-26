# p09 — status

## 20 Dec 2026 — script v1 (weekly-run agent, 4 jobs side by side: p09, valu06, malar02, p10)
- script.md + voice.json v1 written (locked voices from jobs/channel_voices.json; mood per line). Key motion shots marked in script.md; pictures table (reuse vs new) in script.md.
- Next: separate Tamil spell check (+ riddle fairness for p09/p10) → gate 1 (3 separate judges, each ≥ 8.0). This agent has no Agent tool → GATE REQUEST to the parent (brief: GATE1_BRIEF.md).
- 0 credits spent. No pictures/clips in scope.

- 22 Dec: v3 line-fit rewrite written (see script.md top block, jobs/REWRITE_22DEC_V3.md); all lines fit their slots. Next: spell check of changed lines → gate 1.

## 24 Dec 2026 — pictures + free stills animatic (daily run fork)
- 8 Canva AI stills (r1–r8, see IMAGES.txt), dusk courtyard set, locked looks; code dosa-over-moon match (match_p09.py); sound sfx_p09.py (sizzle, whoosh + p07 sfx).
- Animatic v2: P09_riddle5_animatic_v2_9x16.mp4 (16.3 s, answer heard 8.05 s, match 8.6 s), plan_vk.json, build_vk_p09.py. check.py PASS (-13.8 LUFS, -1.3 dBTP) → check_animatic_v2.json. v1 → v2: dropped a tiny duplicate subtitle, moved the sizzle text off Kavin's face, dosa locks over the moon faster.
- Next: gate 2 (3 separate judges + continuity) with GATE2_BRIEF.md. Planned clips shots 1 and 5a = 250 OpenArt credits, only after a pass. 0 credits spent.
- 24 Dec gate 2 on v2: 7.4 · 7.4 · 7.6, continuity FAIL (Kavin shots in daylight, small bottom captions, slow holds, static second 1).
- Animatic v3 (/home/claude/work/p09/P09_riddle5_animatic_v3_9x16.mp4, 16.3 s): Kavin sniff still remade at dusk in Canva (r4), stronger dusk grade on r1/r3/r5/r7, bottom captions size 80 off faces, push-in from frame 1, long holds split (longest shot 1.6 s). check.py PASS (-13.8 LUFS, -1.3 dBTP) → check_animatic_v3.json. Sheets p09_animatic_v3_*.jpg. Next: gate 2 re-check. 0 credits.
- 24 Dec gate 2 on v3: 7.4 · 7.6 · 7.6 (Paati's doorway shots r1/r3/r5 still read as daylight).
- Animatic v4 (/home/claude/work/p09/P09_riddle5_animatic_v4_9x16.mp4, 16.3 s): r1, r3, r5 remade at dusk in Canva (no code grade needed); opening is two framings (wide doorway 0–1.5 s, new close face/hand still r1b 1.5–3.0 s); end hold 12.7–15.5 is two punch-ins. check.py PASS (-13.8 LUFS, -1.3 dBTP) → check_animatic_v4.json. Sheets p09_animatic_v4_*.jpg. Next: gate 2 re-check. 0 credits.
- 25 Dec v5 (daily run fork): stills re-exported from Canva into jobs/p09/img, voice voice-p09-50 into jobs/p09/voice; two-shot opening (doorway → moon close-up), 4-word clue card, end question 'நிலாவா? தோசையா?'. /home/claude/work/p09/P09_animatic_v5_9x16.mp4, 16.3 s, answer 8.05 s, check.py PASS (-13.8 LUFS, -1.4 dBTP). 0 credits. Next: gate 2 re-check.
- 25 Dec gate 2 on v5: 7.9 · 7.9 · 7.9 = 7.90 out of 10, continuity PASS, safety PASS — not passed. All 3 judges: spoken s7 (dosa shape) differs from the card "நிலாவா? தோசையா?" → s7 changed in voice.json and Sarvam re-run dispatched 25 Dec; trim the 12.7–16.3 s ending to ~2 s into the loop; brighten the amavasai/empty-plate shot; add "நான் யார்?" to the clue card. 0 credits.
- 25 Dec 3:40 PM v6: new voice voice-p09-52 (s7 matches the card), answer 8.3 s, ending ~3.1 s straight into the loop, amavasai shot brightened, 'நான் யார்?' on the clue card, captions off the moon; 15.9 s, check.py PASS -14.1 LUFS. plan_vk_v6.json; old voice kept in voice_v50/. 0 credits. Next: gate 2 re-check.
- 25 Dec 3:40 PM: GATE 2 on v6 PASSED — 3 separate judges 8.0 · 8.1 · 8.2 = 8.10 out of 10, continuity PASS, safety PASS. Gate 3: 2 OpenArt clips in one batch (Kling 3.0 std 4 s, no sound, 100 credits each = 200; Personal Project / folder "Thinnai Talks"; start frames = Canva exports DAHeotYvymg, DAHeolx-bIg): K2ZOw0pmplZwsj4btrO5 (Paati leans out, history GDpVxpALYedfmsGDdDER) and fvLfhuFrdrBxdhxogMBh (plate swing, history hzjzOjLJd0KI5E2okNJx). Downloaded to jobs/p09/clips. Credits 10,909 → 10,709. Next run: final build with clips (plan_vk_v6 + clips at shot 1 and 5a) → check.py → 3-judge episode check (max 1 paid re-check) → dashboard OK card. Posting slot Tue 29 (upload Mon 28 1:40 PM).

## 26 Dec 2026 — final build + episode check (daily run)
- Final v1 (plan_final_v1.json): animatic v6 + OpenArt clips at 0.0–0.8 s (c1 Paati leans, 2.5x) and 8.3–9.0 s (c5a plate swing, 2.5x). 15.9 s. check.py PASS after re-mux (builder's -shortest cut 3 video frames; removed -shortest from build_vk_p09.py).
- Episode check v1 (3 separate light-model judges, frame sheets): 7.1 · 7.0 · 6.2 — NOT PASSED. Safety PASS, continuity PASS. Problems: near-static second 1, dead moon frame 1.2 s, "தோசை!" caption fades at 8.95, stock riddle format, flat dosa composite.
- One allowed re-check, no new clips: v2 (plan_final_v2.json) — lean clip at 3.4x so the whole lean is in second 1, hook card ends with the spoken line (3.3 s), bigger "தோசை!", loop frame repeats the hook card. check.py PASS (-14.0 LUFS).
- Re-check v2: 7.0 · 7.3 · 7.8 = 7.37 out of 10 — NOT PASSED. Safety PASS, continuity PASS. Judges: slow middle 3.3–7.9 s (static moon + clue card on near-identical frames), answer spoken at 8.3 before the match, series looks templated (same format as #1–#4), Paati's close-up face differs slightly from the wide shot.
- STOP (paid credits gate step 4). Card to Sriram on the dashboard (post anyway Tue 29 / no post). Video uploaded to the dashboard (/_blob/58fe2fa14b3445578f4246698a986724) and hosted as release post-p09 so it can go out quickly if approved. 0 new credits today (200 spent 25 Dec).
