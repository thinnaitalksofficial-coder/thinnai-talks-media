# kural03 — status (20 Dec 2026, weekly run)
- 20 Dec: script.md + voice.json written (cast, place, shot list with key motion shots, picture needs, locked voices in script.md).
- Waiting: separate Tamil spell check + separate kural-text check + gate 1 (3 judges), brief GATE1_BRIEF.md. No voice, pictures or credits spent yet (0 credits).

- 22 Dec: v3 line-fit rewrite written (see script.md top block, jobs/REWRITE_22DEC_V3.md); all lines fit their slots. Next: spell check of changed lines → gate 1.

## 23 Dec — pictures + free stills animatic (daily run fork), 0 credits
- 5 Canva AI stills k1-k5 (IMAGES.txt; one look line per character reused word for word; k1 = reference). k5 redone once (first try had Vetri in a sleeved T-shirt).
- Built with build_vk_kural03.py (copy of p07 engine) + plan_vk.json; sound sfx_kural03.py (p07 sfx + phone crackle, call-cut beep, phone-filtered caller line l1p). Voice release voice-kural03-49 (lines at 0.1 / 3.0 / 4.45 / 5.7 / 8.1 / 12.95 s).
- Loudness: builder's one-pass loudnorm gave -15.7 LUFS, so after the build: volume +2.6 dB then 4x-oversampled alimiter 0.80 → -14.4 LUFS, TP -1.7. check.py --short PASS (check_animatic.json). 16.3 s.
- Kural card text placed below the faces (0.46 / 0.60 / 0.735 H) so the laughing faces stay clear.
- Video /home/claude/work/kural03/KURAL03_animatic_9x16.mp4 (not committed). Review: kural03_animatic_contact_sheet.jpg, kural03_animatic_first3s.jpg. Brief: GATE2_BRIEF.md.
- Next: gate 2 (3 judges + continuity). If ≥ 7.5 and fixes are not needed: 3 OpenArt clips k1/k3/k4 (≈ 300 credits) in one batch.
