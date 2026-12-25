# y2e02 — status 13 Dec 2026 (scripts_a weekly run)
- script.md + voice.json written (scene table, picture needs, image reuse notes inside script.md).
- Tamil spell check: PENDING — this run had no tool to spawn a separate checker agent. Check folder prepared: /home/claude/work/scripts_a/spellcheck/y2e02 (script.md, voice.json, SPELL_BRIEF.md).
- Voice (Sarvam): NOT dispatched yet — waits for spell-check PASS. Then: push voice.json, dispatch sarvam_voice.yml with batch=y2e02, check timings.json (total 20–30 s, payoff line starting by ~10 s, no clipped lines).
- Pictures/build: not started (later run; Canva AI, see script.md).

GATE 1 (14 Dec): 7.9 / 7.6 / 8.1 = 7.87 NOT PASSED. Fix the script before pictures: (1) cut shot 7 from 6.5 s to ~3.5 s with CTA over the sapling, total ~21 s; (2) say the wonder fact ('Chinna forgot the nut → it became a tree') OVER the sapling shot 4, before the apology; (3) shot 3 ≤ 2 s. Then re-run gate 1. Key motion: s1 digging dirt flying, s4 sapling push-in with dew, s6 Ponni's bow.

GATE 1 re-checks (daily run 15 Dec, 3 separate light judges; spell check PASS each round):
- v2 (reveal ~7 s, wonder fact over sapling): 7.4 / 7.0 / 8.2 = 7.53 (flat narrator hook, double moral, stock twist).
- v3 (new twist: Ponni blames Kannu's big eyes, the same night eyes make him the witness): 8.3 / 7.4 / 8.2 = 7.97.
- v4/v5 (silent night flash + sapling carry the reveal, wordless wing-shade apology, ~17 s): freshness judge 7.6 / 7.6. Hook and safety/craft judges pass (8.3, 8.2).
STOPPED: freshness stays at 7.6 ("squirrel forgets its nut" reads as a stock fable beat). Voice NOT remade (old voice-y2e02-35 no longer matches). Needs Sriram: keep the series lesson with a different trouble (not nuts), or give Mon 21 to another series.

GATE 1 PASS (16 Dec 2026): v6 new trouble — Ponni's sealed hornbill nest ("who locked Ponni in?"), no nuts. Hook 8.1 / freshness 8.3 / safety-craft 8.2 = 8.20, safety gate PASS, spell check PASS. Judges' small fixes applied (shot 6 ~2 s one-line fact, shot 3 paw beat + "இரு… கேட்டுப் பாப்போம்", l1 shocked question only, 3 s end hold, matching end question, s4 medium frame; prompts say "no ground, no depth below"), ~22 s.
- script.md + voice.json now = v6 (script_v6.md / voice_v6.json kept; v1–v5 in git history).
- Voice: sarvam_voice.yml dispatched with batch=y2e02 after this commit. Pictures: not started (6 new Canva stills, 3 key motion shots listed in script.md).

## 19 Dec 2026 — pictures + free animatic (daily run fork)
- Voice voice-y2e02-42 placed by hand: l1 0.1 · l2 2.5 · l3 4.75 · l4 6.4 (twist heard ~6.45 s) · l5 9.4 · l6 11.5 · l7 17.3 · end hold to 22.5 s.
- 7 Canva AI stills (IMAGES.txt) with the E01 trio still as look ref; s5 regenerated once (open hole -> mud wall).
- Build: jobs/y2e02/build_vk_y2e02.py (copy of the p07 engine) + plan_vk.json; sound from jobs/y2e02/sfx.py (code-made, no AI music). Output /home/claude/work/y2e02/Y2_E02_animatic_9x16.mp4 (not in git), 22.5 s.
- check.py --short PASS (1080x1920, 22.5 s, -14.5 LUFS, TP -1.3) -> check_animatic.json.
- Review files: /home/claude/work/y2e02/y2e02_contact_sheet.jpg, y2e02_first3s.jpg, GATE2_BRIEF.md.
- Planned OpenArt clips (after gate 2 passes, one batch): shot 2 clawing, shot 4 beak out of the slit, shot 7 fig handover — Kling 3.0 std 5 s x3 ≈ 339 credits (in plan_vk.json). NOT made.
- Next: gate 2 (3 judges + continuity) on the animatic.

## 19 Dec — GATE 2 on the free animatic (3 separate judges): NOT PASSED (fix script lines + pictures)
- Hook 7.7 · freshness 7.7 · safety/craft 7.6 (continuity FAIL; safety: clawing/breaking the wall is copyable). Mean 7.67.
- Fixes: (1) Chinna only pats/knocks on the wall, no clawing or digging (l2 → e.g. "பொன்னி! நான் திறந்து விடுறேன்!" while patting); Kannu knocks politely and asks (gives Kannu his own move, shows "ask" as an action). (2) Regenerate s3, s5, s7 so Chinna matches s1/s2 (maroon, slender, same eyes). (3) l6 → "இருவாச்சி அம்மா முட்டைக்காக மாசக்கணக்கா உள்ளேயே இருப்பா — அப்பா பழம் ஊட்டுவார்!" over a NEW wide picture (male hornbill passing a fig through the slit), not the reused s4 crop. (4) Comment question → "நீங்க கேட்காம உதவி பண்ணி சொதப்பினது என்ன?" (2 lines, top text off the hollow). (5) Shot 1 → 1.2 s, shot 5 → 1.3 s, shot 6 → 2 s (~19 s total); flash ≤ 40%, 2 frames; captions off the beak. New voice for l2, l6, l7 (spell check first). Then gate 2 again, then clips (pat/knock, beak out, fig handover ~339 credits).

## 20 Dec fix round (daily run fork) — animatic v2 ready for gate 2
- Lines v7 (separate spell check PASS after 2 fixes): l2/l5/l6/l7 as in script.md v7 block. Voice voice-y2e02-47 (run 47); l1/l3/l4 kept from voice-y2e02-42. All new lines end cleanly (no clipping). l6 is 7.25 s raw → atempo 1.1 = 6.6 s.
- Note: voice-y2e02-45 is a STALE release (dispatched before the push landed, old text) — do not use.
- Pictures: s2, s3, s5, s7 regenerated (Chinna matches s1); new s8 father-hornbill-fig wide (IMAGES.txt). s1, s4, s6 kept.
- Builder: flash strength/length now set per shot (flash_a 0.4, flash_d 0.084 = 2 frames).
- Animatic /home/claude/work/y2e02/Y2_E02_animatic_v2_9x16.mp4, 21.6 s; twist heard ~6.0 s. check.py --short PASS (-14.3 LUFS, TP -1.1) → check_animatic_v2.json.
- Review: y2e02_v2_contact_sheet.jpg, y2e02_v2_first3s.jpg, GATE2_BRIEF.md. 0 OpenArt credits.
- Next: gate 2 (3 judges + continuity). If it passes: 3 clips (pat/knock s2, beak s4, father fig s8) = 339 credits.

## 20 Dec — GATE 2 on animatic v2 (3 separate light-model judges): NOT PASSED (7.43, under 7.5 → fix script/pictures, no clips)
- Hook 7.0: shot 1 static with two captions saying the same thing; 1.2–5.85 s calm (patting 2.8 s + Kannu's slow line), twist ~6 s; 6.5 s fact block over two near-still pictures. Fix: drop the bottom hook caption; shot 2 ≈1.5 s, l3 at ~3.2 s, beak by ~4.5 s; fact ≈4 s at normal speed, cut hard on the fig pass; move one paid clip to shot 1 (gasp / paw to mouth) instead of s8.
- Freshness 7.4: "misunderstanding revealed" reads stock; sheepish beat 4.6 s too long; "கேட்டுட்டு உதவு!" banner preachy; end question invites one-liners. Fix: cut the banner (Kannu's knock carries the lesson), sheepish ≈1.2 s, give "மாசக்கணக்கா" a beat or a Chinna "நிஜமாவா?" reaction + a moon-phase flick for "months"; end question that parents argue over.
- Safety PASS (note: crop the 17–21.6 s branch shots so no sky/drop shows). Continuity FAIL: s7 (18.3–21.6 s) Chinna pale tan/stubby, s6 red-brown → regenerate locked to s1. Craft 7.9: caption crossfade ghost at ~15 s (hard cut), s5 soft.
- 0 OpenArt credits. MON 21 HAS NO PASSED VIDEO.
- 24 Dec: script v10 written — 'sorry' beat dropped, Ponni gives Chinna a daily fruit job (l8 'திறக்காத… தினமும் பழம் கொண்டு வா!', l9 'தினமும் வருவேன்!'), black-and-white feather; 19.2 s, twist ~6.0 s; all lines fit (syllable_fit). voice.json v10 (v9 = voice_v9.json). Next: spell check of CHANGED_LINES_24DEC.md → gate 1 (GATE1_BRIEF_24DEC.md). 0 credits.
- 25 Dec v11: spell PASS (l10–l12). Gate 1: 7.7 · 7.8 · 7.6 = 7.70, safety PASS — not passed. Judges: finish by ~15–16 s (fold the 'குஞ்சு வர்ற வரை' fact into the food line), fewer repeats of the s4 wall still, end question has an obvious answer (ask something people answer differently), l1 voice text differs from the top text.
