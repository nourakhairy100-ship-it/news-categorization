# News Categorization

Classifies BBC news text into: business, entertainment, health, politics, science, sport, technology, world.
TF-IDF + Linear SVM.

## Demo
[Add the Streamlit Cloud link here.](https://news-categorization-g4lgwguqvp57gkoziyduql.streamlit.app/)

## How to run
```
pip install -r requirements.txt
streamlit run app.py
```

## Dataset
BBC News dataset from Kaggle (`data/bbc_news.csv`). Labels are taken from the section name in each article link.

## Limitations
English only. Trained on short titles and summaries, so long articles may behave differently.
