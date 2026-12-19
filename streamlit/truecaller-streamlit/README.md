# Truecaller review explorer

[Power BI screenshots and notebook](../../power%20bi/Trucaller%20analysis/) · [Sample CSV](truecaller_reviews.csv) · [Dashboard code](app%20%281%29.py)

Filter by year, rating, sentiment and country, search the review text, then export the selected rows. Search for **spam** and compare the ratings with the unfiltered view. Text search and the existing spam flag measure different things.

## Sample and limits

The CSV contains 1,000 rows for 2019–2024 and 262 unique review texts. It includes existing sentiment labels and spam flags. The dashboard summarizes those values. It does not train a model or estimate spam call volume.

## Run from the repository root

Use Python 3.11 or 3.12 in a virtual environment.

```bash
python -m pip install -r streamlit/truecaller-streamlit/requirements.txt
python -m streamlit run "streamlit/truecaller-streamlit/app (1).py"
```

For Streamlit hosting, enter the exact file path `streamlit/truecaller-streamlit/app (1).py`.
