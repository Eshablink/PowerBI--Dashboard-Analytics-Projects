# Spotify track explorer

Filter the 73 sample tracks by genre, release year, popularity and explicit content. Compare total streams with per-track popularity. Pop has 40 entries, while folk has one, so totals alone favor larger categories.

[Power BI screenshots and report](../power%20bi/spotify%20analysis/) · [Sample data](spotify_data.csv) · [Dashboard code](app.py)

## Run from the repository root

Use Python 3.11 or 3.12 in a virtual environment.

```bash
python -m pip install -r streamlit/requirements.txt
python -m streamlit run streamlit/app.py
```

Try selecting Pop, then clear the genre filter to see how empty selections are handled. The included tracks span 1985–2022. They describe a sample of recorded music, not a complete listening history.

For Streamlit hosting, use the main file path `streamlit/app.py`.
