# Clinical Recall Data Analysis

Exploratory analysis of the FDA "Recalls, Market Withdrawals & Safety Alerts" listing. A Jupyter notebook cleans the data, explores recall volume by year, brand, company and product type, and applies NLP (word clouds and LDA topic models) to the product descriptions and recall reasons. A small optional script loads the raw spreadsheet into PostgreSQL.

## What it does

- Cleans the raw spreadsheet: fills missing values, treats an empty "Terminated Recall" as not terminated, drops duplicates and merges near-duplicate brand names with fuzzy matching.
- Explores recalls per year, top brands, companies and product types, and terminated vs. not-terminated recalls. The notebook notes a rise in recalls from 2021 to 2023 and only speculates about the cause.
- Splits multi-valued product types into one row each.
- Text pipeline: lowercase, strip punctuation, stop-word removal, lemmatization (NLTK).
- Word clouds and 5-topic LDA models (gensim) for product descriptions and recall reasons, exported as interactive pyLDAvis pages.
- Optional: load the raw data into a local PostgreSQL `RECALL` table.

## Outputs

| File | Content |
|---|---|
| `output/recall-reason-wordnet.png` | Word cloud of recall reasons |
| `output/product-description-wordnet.png` | Word cloud of product descriptions |
| `output/recall_lda_visualization.html` | pyLDAvis topic explorer, recall reasons |
| `output/product_lda_visualization.html` | pyLDAvis topic explorer, product descriptions |
| `data/transformed/transformed_recall_data.csv` | Cleaned, tokenized dataset written by the notebook |

The HTML files are standalone; download and open them in a browser.

## Tech stack

| Area | Tools |
|---|---|
| Analysis | Python, pandas, NumPy, Jupyter notebook |
| Visualization | matplotlib, seaborn, wordcloud, pyLDAvis |
| NLP | NLTK, gensim (LDA), fuzzywuzzy |
| Database (optional) | PostgreSQL via psycopg |

## Project structure

```
data/raw/          source FDA spreadsheet (.xlsx)
data/transformed/  cleaned CSV produced by the notebook
eda/eda.ipynb      cleaning, EDA, text analysis, LDA
sql/recall.sql     CREATE TABLE for RECALL
sql/insertData.sql parameterized INSERT
db_init.py         psycopg connection to local PostgreSQL
insertData.py      creates the table and loads the xlsx
output/            word clouds and LDA visualizations
```

## Setup and run

```bash
pip install -r requirements.txt
pip install openpyxl jupyter      # needed to read the .xlsx / run the notebook
jupyter notebook eda/eda.ipynb    # run from the eda/ folder (paths are relative)
```

NLTK data (stopwords, punkt, wordnet) is downloaded by the notebook on first run.

### Optional: load into PostgreSQL

```bash
pip install "psycopg[binary]"
python insertData.py              # run from the repo root
```

This needs a local PostgreSQL server with a `clinicalrecall` database. Connection settings (database, user, password, host, port) are hardcoded in `db_init.py`; edit them to match your setup.

## Known limitations / next steps

- No written summary of findings yet; conclusions live only in notebook comments.
- `requirements.txt` omits `psycopg`, `openpyxl` and Jupyter, and lists the stdlib `pprint`.
- Database credentials are hardcoded in `db_init.py`; they should move to environment variables.
- The notebook does not use the PostgreSQL table; the DB load is a separate step.
- No tests.
