# Industry–Academia Skill Gap Analytics

This project provides an end-to-end analytics solution to identify and visualize the skill gap between academic curriculum and industry demand.

## Features
- Scrapes & preprocesses job postings (Python, BeautifulSoup, pandas).
- Extracts skills using NLP (spaCy, scikit-learn).
- Matches academic course outcomes with job market skills.
- Provides Power BI dashboard to visualize skill gaps.

## Folder Structure
- `data/` : Sample datasets (job postings & academic curriculum).
- `scripts/` : Python scripts for scraping, preprocessing, analysis.
- `notebooks/` : Jupyter notebooks for EDA & NLP pipeline.
- `powerbi/` : Power BI template.

## Setup
```bash
pip install -r requirements.txt
```

## Run Example
```bash
python scripts/scraper.py
python scripts/preprocessing.py
python scripts/nlp_analysis.py
```

## Impact
- Helps align academic curriculum with industry needs.
- Improves placement readiness of students.
