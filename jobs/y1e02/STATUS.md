# y1e02 — status 13 Dec 2026 (scripts_a weekly run)
- script.md + voice.json written (scene table, picture needs, image reuse notes inside script.md).
- Tamil spell check: PENDING — this run had no tool to spawn a separate checker agent. Check folder prepared: /home/claude/work/scripts_a/spellcheck/y1e02 (script.md, voice.json, SPELL_BRIEF.md).
- Voice (Sarvam): NOT dispatched yet — waits for spell-check PASS. Then: push voice.json, dispatch sarvam_voice.yml with batch=y1e02, check timings.json (total 20–30 s, payoff line starting by ~10 s, no clipped lines).
- Pictures/build: not started (later run; Canva AI, see script.md).

GATE 1 (14 Dec): 8.3 / 8.6 / 8.2 = 8.37 PASS. Must-do: (1) make a Kandasamy reference sheet FIRST (white veshti, cream shawl, thick black glasses, stick, fixed face) and use it + sundaram_sheet in every shot (Sundaram's moustache must stay); (2) shot 2 ≤ 2.5 s, shot 5 ≤ 3 s; (3) letter text unreadable, no postal logos. Key motion: s1 palm + door thud push-in, s3 push past shoulder to softening face, s4 tears + door opening.

## 20 Dec — Kandasamy sheet + 6 Canva stills + free animatic (weekly run, agent y1e02)
- Worktree /home/claude/wt/y1e02. Voice voice-y1e02-37 used as-is (l1 3.90, l2 4.39, l3 4.17, l4 4.30, l5 3.41 s); lines placed by hand.
- Kandasamy reference sheet made FIRST (Canva MAHeRPWqKF8), then s1–s6 with both sheets as refs (IMAGES.txt). Bicycle parked in s1 and s6; s6 = new still (plain red pillar box, no emblem) instead of E01 y1_shot6 (riding on the road).
- Builder jobs/y1e02/build_vk_y1e02.py (copy of p07 engine + 'pre_af' option: compressor/limiter before loudnorm, needed because the raw mix sat at -16.6 LUFS with -0.5 dB peaks). Code-made sfx: jobs/y1e02/sfx_y1e02.py (thud, creak, bell, pad).
- Timeline: s1 0–3.75 (thud jolt + fast push on palm) · s2 3.75–6.2 (2.45 s) · reaction crop of s1 on Kandasamy 6.2–8.0 · s3 8.0–11.5 (apology heard ~8.2 s) · s4 11.5–15.8 · s5 15.8–18.6 (2.8 s) · s6 18.6–21.625 CTA.
- Animatic /home/claude/work/y1e02/Y1_E02_animatic_9x16.mp4, 21.6 s; check.py --short PASS (-14.7 LUFS, TP -1.4) → check_animatic.json. Review: y1e02_contact_sheet.jpg, y1e02_first3s.jpg. 0 OpenArt credits.
- Next: GATE 2 (brief GATE2_BRIEF.md).

## 21 Dec — rebuilt in a fresh container (daily run), 0 credits
- Stills re-exported from Canva (IMAGES.txt), letter writing softened again with jobs/y1e02/blur_letters.py (now in git; originals in img/orig), voice voice-y1e02-37, sfx_y1e02.py. Animatic /home/claude/work/y1e02/Y1_E02_animatic_9x16.mp4, 21.625 s, check.py --short PASS (same numbers as check_animatic.json). Sheets refreshed. Ready for gate 2.

## 21 Dec follow-up — v2 animatic (free fixes after gate 2 v1 7.67)
- 5 new Canva stills (media in IMAGES.txt v2 block): s4 (shawl stripe), s4b hand leaving the door, s5 + s6 Sundaram per sheet, s2b letter close-up; fix_v2_stills.py re-tones the s5 forearms and builds s2b (crop + blur).
- Builder: high-contrast captions (cap_style hc) + 'no_fade_out' (hard caption cuts). Plan v2 in plan_vk.json (v1 = plan_vk_v1_animatic.json).
- /home/claude/work/y1e02/Y1_E02_animatic_v2_9x16.mp4, 20.875 s, check.py --short PASS (check_animatic_v2.json). Review: y1e02_v2_contact_sheet.jpg, y1e02_v2_first3s.jpg. 0 credits.
- Story fix NOT done (needs a voice change): judges asked for one specific memory detail in the brother's letter. Next: gate 2 on v2.
