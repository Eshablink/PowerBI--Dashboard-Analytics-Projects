# Truecaller Intelligence — Customer Sentiment & Brand Intelligence

Independent portfolio project, not affiliated with Truecaller. A browser-first review exploration workspace that needs no server, credentials, or runtime external APIs.

**Features:** combined search, year, country, rating and sentiment filters; optional unique-text deduplication; KPI cards; historical rating and sentiment views; keyword theme drilldowns; experiment hypotheses; sortable, paginated reviews; CSV export.

## Data and limitations

The original repository's `streamlit/truecaller-streamlit/truecaller_reviews.csv` is a historical portfolio sample with 1,000 rows, 262 distinct review texts, and existing sentiment labels (521 positive, 344 negative, 135 neutral). Dates range from 2019 to 2024. Provenance and collection methods have not been independently established; wording is highly templated and should be treated as illustrative, not verified customer reviews or a representative brand sample. Labels and spam flags are source columns, not evaluated model predictions. No accuracy, actual growth, ad campaign results, or real customer outcomes are claimed.

Unique mode keeps the earliest dated row (ID breaks ties) per normalized text **within the selected filters**. Keyword themes can overlap, and are not validated topic classifications. Theme counts and negative counts describe selected rows; suggested experiments are hypotheses, not real performance.

## Reproduce

From the original repository root:
```sh
python truecaller/prepare_data.py streamlit/truecaller-streamlit/truecaller_reviews.csv
node --test truecaller/test.mjs
python -m http.server 4174 --directory truecaller
```
For a dedicated copy, supply its copied sample CSV to the same preparation script. Browser QA: install Playwright and Chromium, then run `node truecaller/browser.cjs`. No mandatory paid dependencies.

Original Power BI report, notebook and Streamlit work remain untouched in the portfolio repository.
