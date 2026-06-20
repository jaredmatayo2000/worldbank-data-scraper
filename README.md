# Government Data Scraper

A Python ETL project that collects data from:

- Websites
- APIs
- CSV files

The data is:

- Extracted
- Cleaned
- Normalized
- Validated
- Stored in MongoDB

## Setup

```bash
git clone <repository-url>

cd government-data-scraper

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

Run MongoDB

```bash
mongod
```

Run Project

```bash
python src/main.py
```

Run Tests

```bash
pytest
```
git init

git add .

git commit -m "Initial commit"

git branch -M main

git remote add origin https://github.com/YOUR_USERNAME/government-data-scraper.git

git push -u origin main