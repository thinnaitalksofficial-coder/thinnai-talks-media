# p07 — status 13 Dec 2026 (scripts_b run)
- script.md + voice.json written (draft). Scene table + pictures-needed table (reuse vs new) in script.md.
- Tamil spell check: NOT RUN — this run had no tool to spawn a separate agent. Parent must run it on jobs/p07/script.md + jobs/p07/voice.json (separate agent, sonnet) and loop until PASS.
- Voice: NOT dispatched (waits for spell-check PASS). Then: gh api -X POST repos/thinnaitalksofficial-coder/thinnai-talks-media/actions/workflows/sarvam_voice.yml/dispatches -f ref=main -f "inputs[batch]=p07"
- Pictures/build: not in scope of this run.

GATE 1 (14 Dec): 7.3 / 7.1 / 7.5 = 7.30 NOT PASSED. Rewrite: answer (tongue) at ~9–10 s not 13 s — merge shots 2+3 (Malar's chess guess + Paati pointing at her mouth), countdown ~1 s, then 2 quick laughs + CTA, total 20–22 s; Paati says the 'guards on leave' joke herself (affectionate, no lingering on missing teeth); lamp unlit/cropped; only 2 kids in shot 5. New voice needed. Re-run gate 1. Key motion: s5 tongues out + crossed eyes, s1 finger punch-in, s7 laugh.

GATE 1 re-checks (daily run 15 Dec, 3 separate light judges; spell check PASS each round):
- v2 (answer ~9.5 s): 7.8 / 8.0 / 7.8 = 7.87. v3 (clap jolt, 1.5 s countdown): 7.4 / 7.8 / 8.1 = 7.77 (clue gave the answer away).
- v4 (vague clue, queen misdirect, matched CTA): hook 8.0, freshness 7.0. v5 (gag before the spoken answer, Paati's joke as the closing punchline): freshness 7.4.
STOPPED: freshness judge rates "32 guards = tongue" as the most guessable riddle for Tamil viewers. Voice NOT remade. Needs Sriram: swap riddle #4 for a rarer original riddle from the Riddle bank rule, or keep this one and accept ~7.7.
