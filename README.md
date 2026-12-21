# Analytics portfolio — original reports and compatibility demos

The two analytics projects now have independent repositories:

- [SoundPulse — Music & Growth Intelligence](https://github.com/Eshablink/soundpulse)
- [Truecaller Intelligence — Customer Sentiment & Brand Intelligence](https://github.com/Eshablink/truecaller-intelligence)

This repository preserves the original reports, datasets, notebooks, Streamlit code and existing live URLs. Each independent repository contains a copy of its relevant original work.

## SoundPulse — Music & Growth Intelligence

**[Try SoundPulse](https://eshablink.github.io/PowerBI--Dashboard-Analytics-Projects/soundpulse/)** · [Project documentation and reproducible ML evaluation](soundpulse/README.md)

The upgraded browser-native music intelligence workspace explores **11,400 unique sampled tracks across 114 genres** from a checksum-verified 114,000-row public catalog snapshot. Interactive filters, popularity distributions, artist comparisons, audio-feature correlations, CSV export and growth experiment hypotheses. A fixed primary-artist holdout compares ridge regression against the training-mean baseline (test MAE 19.222 vs 19.715). This is a limited historical score benchmark, not a forecast or campaign result.

The new project deploys independently of paid APIs or a hosted backend; the public build includes data and is tested with automated browser checks. The original Power BI, Streamlit and Truecaller work is preserved below.

![SoundPulse desktop dashboard](assets/soundpulse/soundpulse-desktop.jpg)

[View mobile screenshot](assets/soundpulse/soundpulse-mobile.jpg)

[Open portfolio](https://eshablink.github.io/PAIRADOX/portfolio/) · [Explore Truecaller](https://eshablink.github.io/PAIRADOX/portfolio/analytics.html#truecaller) · [Explore Spotify](https://eshablink.github.io/PAIRADOX/portfolio/analytics.html#spotify)

The interactive previews run in your browser with sample data. No account or installation is required.

Explore app reviews and music trends using Power BI, Python, Streamlit and Plotly. Select a report for screenshots, or run the dashboards with the included sample files.

| Project | Question | Explore |
| --- | --- | --- |
| Truecaller | How do review sentiment and mentions of spam vary by year? | [Power BI and notebook](power%20bi/Trucaller%20analysis/) · [Streamlit](streamlit/truecaller-streamlit/) |
| Spotify | Which genres dominate the track sample, and how does popularity vary by release year? | [Power BI](power%20bi/spotify%20analysis/) · [Streamlit](streamlit/) |

## Truecaller Intelligence

[New review intelligence dashboard](https://eshablink.github.io/PowerBI--Dashboard-Analytics-Projects/truecaller/) · [Sample methodology and limits](truecaller/README.md)

A browser-first customer review workspace with keyword-theme analysis, sentiment, ratings, filters, unique-text view and CSV export. This is an illustrative portfolio sample, not independently verified customer feedback. Original work follows.

![Truecaller Intelligence screenshot](assets/truecaller/desktop.jpg)

[Mobile screenshot](assets/truecaller/mobile.jpg)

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
