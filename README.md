# Truecaller and Spotify analytics

[Open portfolio](https://eshablink.github.io/PAIRADOX/portfolio/) · [Explore Truecaller](https://eshablink.github.io/PAIRADOX/portfolio/analytics.html#truecaller) · [Explore Spotify](https://eshablink.github.io/PAIRADOX/portfolio/analytics.html#spotify)

The interactive previews run in your browser with sample data. No account or installation is required.

Explore app reviews and music trends using Power BI, Python, Streamlit and Plotly. Select a report for screenshots, or run the dashboards with the included sample files.

| Project | Question | Explore |
| --- | --- | --- |
| Truecaller | How do review sentiment and mentions of spam vary by year? | [Power BI and notebook](power%20bi/Trucaller%20analysis/) · [Streamlit](streamlit/truecaller-streamlit/) |
| Spotify | Which genres dominate the track sample, and how does popularity vary by release year? | [Power BI](power%20bi/spotify%20analysis/) · [Streamlit](streamlit/) |

## Truecaller

![Truecaller Power BI report](power%20bi/Trucaller%20analysis/Screenshot%202025-09-19%20141206.png)

The Streamlit sample has 1,000 rows from 2019–2024. Of those, 521 are labeled positive, 344 negative and 135 neutral. Only 262 distinct review texts appear, so repeated wording can skew the breakdown. These labels describe the sample and do not measure classifier accuracy.

## Spotify

![Spotify Power BI report](power%20bi/spotify%20analysis/Screenshot%202025-09-19%20141510.png)

The Streamlit sample includes 73 tracks across seven genres. Pop accounts for 40 tracks, so compare per-track metrics alongside total streams when ranking genres. These results describe this selection only.

## Run locally

From the repository root, use Python 3.11 or 3.12 in a virtual environment. Run one dashboard at a time.

```bash
python -m pip install -r streamlit/requirements.txt -r streamlit/truecaller-streamlit/requirements.txt
python -m streamlit run streamlit/app.py
# Stop with Ctrl+C before starting the second dashboard
python -m streamlit run "streamlit/truecaller-streamlit/app (1).py"
```
