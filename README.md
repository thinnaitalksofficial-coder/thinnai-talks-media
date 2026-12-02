# Thinnai Talks pipeline

Cloud jobs for the Thinnai Talks channel, run by GitHub Actions so no laptop is needed.

| Workflow | What it does | Needs |
| --- | --- | --- |
| Kaggle - start clip batch | Uploads `jobs/<batch>/shots` + `prompts.csv` as a Kaggle dataset and starts the Wan 2.2 notebook on 2x T4 | secrets `KAGGLE_USERNAME`, `KAGGLE_KEY` |
| Kaggle - collect clips | When the notebook is finished, publishes `thinnai_clips.zip` as a release | same |
| Sarvam - make voice | Reads `jobs/<batch>/voice.json`, makes each line with the Sarvam API, joins them, writes `timings.json` | secret `SARVAM_API_KEY` |
| Host finished videos | A push to `stage/<id>` becomes release `post-<id>` with public links for Windsor.ai | none |
| Delete hosted files | Removes a release after posting | none |

Secrets are added by the channel owner in Settings > Secrets and variables > Actions. Never commit keys.
