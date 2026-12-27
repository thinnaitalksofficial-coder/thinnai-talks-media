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

## 23 Dec 3:35 PM — animatic v2 (gate-2 fixes), 0 credits
- Gate 2 v1: 7.9 · 7.7 · 7.5 = 7.70, continuity FAIL (k4 phone melted into her hand, Vetri small/soft), 8 s on k5, meaning line only 1.2 s.
- New Canva stills k4a (clean phone hand), k4b (Vetri large and sharp), k6 (Kamalam relieved laugh close-up) — see IMAGES.txt.
- Re-cut: 5.6–6.7 k4a, 6.7–7.9 k4b, then k5 wide 7.9–9.4 / k6 9.4–11.0 / k5 Vetri side 11.0–12.8 / k6 12.8–14.4 / k5 two-shot 14.4–16.0 — no framing holds > 1.8 s. Kural voice l5 from 7.95 (was 8.1), l6 12.8 (was 12.95); "குறள் எண் 423" 7.95–12.75; meaning line 10.2–12.75 (2.55 s, was 1.2 s). Total 16.0 s (was 16.3). Voice unchanged (voice-kural03-49), script = passed v3.
- Loudness: pre-loud -15.7 → volume +3.2 dB, 4x-oversampled alimiter 0.70 level=false → -14.8 LUFS, TP -2.8. check.py --short PASS (check_animatic_v2.json).
- /home/claude/work/kural03/KURAL03_animatic_v2_9x16.mp4 (not committed). Review: kural03_v2_contact_sheet.jpg, kural03_v2_first3s.jpg. plan_vk.json = v2 (v1 kept as plan_vk_v1_animatic.json).
- Next: gate 2 again (3 judges + continuity). Motion plan unchanged in count: k1, k3, k4a ≈ 300 credits after a pass.
- 24 Dec: script v4 (for animatic v3) written — l6 dropped; phone buzzes again at 11.9 and Kamalam answers 'மறுபடியும் பேரனா?' (l7 NEW, 12.4–13.8), last frame phone at ear loops to frame 1; 13.9 s; kural 8.0–12.35, meaning 2.55 s; shot 7 reuses k4a (0 new pictures). voice.json v4 (v3 = voice_v3.json). Next: spell check CHANGED_LINES_24DEC.md → gate 1 (GATE1_BRIEF_24DEC.md) → voice l7 only → animatic v3.
- 25 Dec v5: kural text exact (drop the trailing period in plan_vk.json when rebuilding). Gate 1: 7.4 · 7.8 · 7.7 = 7.63, safety PASS — not passed. Judges: opening caller line too long (cut to ≤ 2 s or cold-open on something odd), scam idea is stock, from 9.3 s kural + meaning + question + subtitle compete — one text block at a time; add a short new caller line before "மறுபடியும் பேரனா?".

## 26 Dec 2026 — daily run script fork
- v6 written (script.md top block): odd cold open — the real Vetri sits beside paati while the phone "Vetri" claims to be in hospital; paati hands him the phone; he answers. One text block at a time; new caller line (பேத்தி) before the comeback. 16.4 s, kural 423 exact, "குறள் எண் 423" on screen 6.6–9.0. 4 new pictures (k1n, k2n, k3n, k7n). Changed lines: CHANGED_LINES_26DEC.md. Gate-1 brief: GATE1_BRIEF_26DEC.md.
- NOT YET CHECKED: separate spell check + 3 gate-1 judges must be run by the parent (this fork may not start sub-agents). 0 credits.
- 26 Dec 3:40 PM: gate 1 on v6 (3 haiku judges): 5.5 · 5.8 · 5.5 — NOT PASSED. All 3: the real grandson beside Paati in frame 1 answers the hook (twist given away at 0 s); still the stock 'grandson in hospital' scam call (4th version); kural block 4.4 s over reused shots; second call after the moral. Spell check flagged kural line 2, but that was the parent's wrong reference in the brief — the script's 'மெய்ப்பொருள் காண்ப தறிவு' is the standard printed text of kural 423 (no change needed). Next: NEW premise for this episode (not a scam call), keep kural 423 only if it fits.

## 27 Dec 2026 — daily run script fork: v7 NEW premise
- v7 (script.md top block): no scam call. New cast + place: Saroja paati (apartment owner), neighbours Jaya + Rani, new tenant Ilango, Tiruchi apartment corridor at 2 AM. Gossips hear a voice in the "alone" tenant's room; Saroja knocks; kids on his laptop say "குட் மார்னிங் சார்!" (twist 5.1 s): he teaches Tamil to kids in Canada, where it is morning. The kids recite kural 423 line 1, Saroja finishes line 2 at the gossips (kural 8.2–12.6 over moving shots, "குறள் எண் 423" chip); Jaya asks him to take her grandson too. 16.0 s, all lines fit (syllable_fit). voice.json = v7 (v6 kept as voice_v6.json). CHANGED_LINES_27DEC.md, GATE1_BRIEF_27DEC.md.
- Fork's own Tamil read: no errors found. NOT YET CHECKED by separate agents: spell check + 3 gate-1 judges must be run by the parent (forks may not start sub-agents). No voice dispatched. 0 credits.
