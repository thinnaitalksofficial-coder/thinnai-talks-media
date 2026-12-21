# malar01 — status 13 Dec 2026 (scripts_b run)
- script.md + voice.json written (draft). Scene table + pictures-needed table (reuse vs new) in script.md.
- Tamil spell check: NOT RUN — this run had no tool to spawn a separate agent. Parent must run it on jobs/malar01/script.md + jobs/malar01/voice.json (separate agent, sonnet) and loop until PASS.
- Voice: NOT dispatched (waits for spell-check PASS). Then: gh api -X POST repos/thinnaitalksofficial-coder/thinnai-talks-media/actions/workflows/sarvam_voice.yml/dispatches -f ref=main -f "inputs[batch]=malar01"
- Pictures/build: not in scope of this run.

GATE 1 (14 Dec): 8.1 / 8.2 / 8.6 = 8.30 PASS. Must-do: (1) shot 6 ≤ 3.5 s (rabbit shadow + giggle), Paati laugh + CTA on end card; (2) draw shot 1 shadow and shot 4 broom bristles with the SAME spiky silhouette; (3) add Malar comfort line 'பயப்படாதே, நான் இருக்கேன்' before the tease (needs a 1-line voice add); (4) generate shot 6 (3 characters) first and check faces. Key motion: s1 shadow flicker, s4 broom lifted + shadow vanishes, s6 rabbit shadow wiggle.

## 20 Dec (weekly run) — comfort line + stills + preliminary animatic
- Worktree /home/claude/wt/malar01. Voice voice-malar01-40 downloaded to /home/claude/work/malar01/voice (m1–m7; back-to-back 23.2 s).
- Must-do 3: comfort line added to voice.json as **m4b** (Malar, calm) "பயப்படாதே, நான் இருக்கேன்!" — after the broom reveal (m4), before Kavin's bravado (m5) and Malar's tease (m6). **Separate spell check of this line NOT yet done** (no Agent tool in this run) → voice NOT dispatched yet.
- Must-dos 2 + 4: 6 new Canva stills (IMAGES.txt). Shot 6 (3 characters) made first and faces checked. Shot 1 made with the s4 broom as reference: shadow = same fan of thin spikes as the bristles.
- Engine jobs/malar01/build_vk_malar01.py (copy of p07 + "flicker" box option + skips a missing voice file). plan_vk.json timeline (25.5 s): s1 0–2.5 hook (shadow flicker) · s2 2.5 · s3 4.65 (clue) · s4 reveal 8.85 ("பேய் = துடைப்பம்!", m4 speech ~8.9 s) · 4b comfort 12.75 · 5a 14.55 · 5b 17.65 · s6 rabbit 19.85–23.0 (3.15 s ≤ 3.5, must-do 1) · end card 23.0–25.5 Paati laughing + CTA (m7 Paati over s6, ends 23.0).
- Preliminary animatic /home/claude/work/malar01/ep/MALAR_E01_animatic_v1_9x16.mp4 (m4b slot silent → check.py fails only on "silence > 1.5 s at 12.7 s", as expected). Contact sheet /home/claude/work/malar01/malar01_v1_contact_sheet.jpg. Fix after sheet: hook caption moved low (was covering the shadow), end-card crop lifted.
- NEXT: (a) separate spell check of m4b → (b) push voice.json, dispatch sarvam_voice.yml batch=malar01 (re-voices all 8 lines; place by timings) → (c) rebuild, check.py --short → (d) gate 2 (3 judges + continuity). 0 OpenArt credits spent.

## 21 Dec follow-up — voice + full animatic
- m4b separate spell check PASS (21 Dec). sarvam_voice.yml batch=malar01 → release voice-malar01-48 (all 8 lines re-voiced; m4b 3.08 s with 0.27 s lead-in).
- Re-timed for m4b: shot 4b 12.3–15.05, later lines +0.55 s, total 26.0 s (plan v1 kept as plan_vk_v1_prelim.json). Builder now has the high-contrast caption box (cap_style hc) + hard caption cuts (no_fade_out).
- 6 Canva stills re-exported (IMAGES.txt designs). /home/claude/work/malar01/MALAR_E01_animatic_9x16.mp4, 26.0 s, check.py --short PASS (check_animatic.json, -14.3 LUFS, TP -1.2). Review: malar01_contact_sheet.jpg, malar01_first3s.jpg. 0 credits.
- Next: gate 2 (GATE2_BRIEF.md: 3 judges + continuity), then the planned 3 clips (~300–375 credits) only if it passes.
