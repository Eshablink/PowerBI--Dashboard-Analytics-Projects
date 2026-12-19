# Truecaller app review analysis

[Open the analysis notebook](truecaller_sentiment_analysis.ipynb) · [Download the Power BI report](truecaller%20analysis.pbix) · [Explore the Streamlit sample](../../streamlit/truecaller-streamlit/)

## What the project measures

The notebook processes app store reviews, cleans the text and assigns sentiment using polarity scores. The dashboard lets you compare ratings, review sentiment and mentions of spam. A mention of spam reflects what someone wrote in a review. It cannot establish how many spam calls a person received.

## Report gallery

![Truecaller report page 1](Screenshot%202025-09-19%20141206.png)

![Truecaller report page 2](Screenshot%202025-09-19%20142607.png)

![Truecaller report page 3](Screenshot%202025-09-19%20142620.png)

## Interpreting the data

Repeated review text and the language of each review can affect sentiment scores. The Streamlit demo uses a bundled sample with existing labels. A separate human-labeled test set would be needed to measure classification accuracy.
