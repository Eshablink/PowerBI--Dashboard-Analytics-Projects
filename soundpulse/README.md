# SoundPulse — Music & Growth Intelligence

[Live demo](https://eshablink.github.io/PowerBI--Dashboard-Analytics-Projects/soundpulse/) • [Original Power BI report](../power%20bi/spotify%20analysis/) • [Original Streamlit explorer](../streamlit/)

An independent, static browser dashboard for comparing track popularity and audio features, exploring artist/genre cohorts, and forming testable promotion hypotheses.

## Data and methodology

- Source: [Maharshi Pandya, Spotify Tracks Dataset](https://huggingface.co/datasets/maharshipandya/spotify-tracks-dataset), which lists a BSD license and regression/classification tasks. Pinned CSV revision: [c4609440b24ac4075899f6e60b33775acbe00827](https://huggingface.co/datasets/maharshipandya/spotify-tracks-dataset/blob/c4609440b24ac4075899f6e60b33775acbe00827/dataset.csv). SHA-256 is checked before processing. We retain source attribution and use catalog metadata/audio-feature values only; no audio, album artwork, personal listening records or Spotify API calls are included.
- Source rows: 114,000; 113,999 valid rows after required-field and sanity checks. Select up to 100 tracks per genre via deterministic hash-ordering and round-robin allocation; remove duplicate track IDs globally. Final browser dataset: **11,400 unique track IDs across 114 genres**. This intentionally genre-balanced subset is not market share or a representative sample of worldwide listening.
- Popularity (0–100) describes the publisher's historical snapshot score, not streams, engagement, conversion, revenue or a future outcome. No release dates or user-level funnel data are present.
- High popularity is an exploratory threshold of score ≥ 70. Genre and artist charts rank mean popularity, not cumulative score; minimum cohort sizes are shown. Pearson correlations use the filtered selection with at least five rows and nonzero variance. Suggested experiments are hypotheses, not verified growth lifts. Test real click-through or conversion metrics separately.
- CSV exports are filtered and sorted; potential spreadsheet formulas in text fields are escaped.

## Reproducible ML evaluation

Standardized ridge regression (alpha=10, fixed in advance) uses 11 track features: danceability, energy, valence, acousticness, instrumentalness, speechiness, liveness, loudness, tempo, duration, and explicit flag. No artist/track identity or popularity-derived feature is input. Split by deterministic hash of normalized primary artist (first listed artist), keeping primary artist names disjoint across splits. Other collaborators and alternate recording IDs can still overlap. The target is contemporaneous snapshot popularity, not future forecasting. Clip model predictions to 0–100 before scoring. Compare against training-mean popularity on the same test data with no test tuning.

| Model | Test MAE | Test RMSE | Test R² |
|---|---:|---:|---:|
| Training-mean baseline | 19.715 | 23.156 | ~0 |
| Ridge regression | 19.222 | 22.814 | 0.0294 |

Training: 9,176 tracks, 4,635 distinct primary artists. Test: 2,224 tracks, 1,117 distinct primary artists. The 0.493-point MAE improvement and low R² indicate weak explanatory performance. Do not use as an operational recommendation or forecast. The actual generated metrics are displayed on the dashboard.

## Run locally

Python 3.12 recommended. From repository root:

```sh
python -m pip install -r soundpulse/requirements.txt
python soundpulse/prepare_data.py
python -m http.server 8000 --directory soundpulse
```

Open http://localhost:8000. The source download is only required at build time; a successful static deployment bundles generated data.json and requires no login, API key, server inference or database. Browser data is processed locally.

```sh
node --test soundpulse/tests/analytics.test.mjs
npm install --no-save --no-package-lock playwright@1.51.1
npx playwright install chromium
mkdir -p soundpulse/screenshots
node soundpulse/tests/browser.cjs
```

The public workflow builds the data, runs unit and browser checks, generates screenshots, and packages only static HTML/CSS/JS/data. If Pages is not enabled: repository Settings → Pages → select GitHub Actions, then run the SoundPulse public demo workflow. Original Power BI and Streamlit files remain unmodified.
