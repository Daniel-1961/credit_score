# Credit Risk Scoring Model — Bati Bank BNPL

Building a credit scoring model for Bati Bank's Buy-Now-Pay-Later service, using
transaction data from the Xente eCommerce platform.

## Goals
1. Define a proxy variable to label customers as high risk (bad) or low risk (good)
2. Select features that predict that proxy
3. Predict a risk probability for a new customer
4. Convert risk probability into a credit score
5. Predict the optimal loan amount and duration

## Project structure
```
├── .github/workflows/   # CI: runs tests automatically on every push
├── data/
│   ├── raw/             # original data from Kaggle (not committed to git)
│   └── processed/       # cleaned / feature-engineered data (not committed)
├── notebooks/           # exploration and analysis (EDA, experiments)
├── scripts/             # runnable scripts (e.g. training, data download)
├── src/                 # reusable project code (importable package)
├── tests/               # unit tests
└── requirements.txt     # Python dependencies
```

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Data
Download the Xente dataset from Kaggle
([atwine/xente-challenge](https://www.kaggle.com/datasets/atwine/xente-challenge))
and place `data.csv` in `data/raw/`.

## Credit Scoring Business Understanding
_To be completed in Task 1._
