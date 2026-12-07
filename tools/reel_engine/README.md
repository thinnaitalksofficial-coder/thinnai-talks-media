# Thinnai Talks reel engine

Our Canva stills + a code-driven page (camera moves, crossfades, timed Tamil text, bell pulse, vignette) + Sarvam voice lines + simple sound design → a finished 1080x1920 Short in about 90 seconds, no GPU, no Kaggle.

- `build.py <episode_dir> --lib <lemo-opuscar clone>`: needs `plan.json`, `img/*.png` (1920x1080 Canva exports), `voice/<line_id>.wav`. Renders with the headless-Chrome frame renderer from the lemo-opuscar library (MIT code), mixes voice + bell + tin rattle + quiet crickets, masters to -14 LUFS.
- `check.py <video> [--full]`: automatic technical gate (size, length, A/V match, loudness, true peak, black, frozen, silence). A separate review agent still checks faces, crop and text on a frame sheet.
- `index.html`: the page template; everything comes from `plan.json`.
- Font: Noto Sans Tamil (SIL Open Font License 1.1).
