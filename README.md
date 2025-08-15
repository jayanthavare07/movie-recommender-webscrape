# Movie Recommender System with Web Scraping

An end-to-end, portfolio-ready project that:
- Scrapes fresh movie data (demo: IMDb public pages)*
- Cleans & stores data in SQLite
- Explores data with simple EDA
- Trains content-based and SVD-based recommenders
- Evaluates with offline metrics
- Deploys an interactive Streamlit app
- Includes automation examples (cron, Airflow DAG)

> **Important:** Before scraping any website, read its Terms of Service and robots.txt.
> This repository contains example code and CSS selectors for educational purposes.
> Replace targets or use an official API (e.g., TMDB) if required by the site's TOS.

## Project Structure
```
movie-recommender-webscrape/
  data/
    raw/
    processed/
  dags/
  models/
  reports/
    figures/
  scripts/
  src/
    app_streamlit.py
    config.py
    db.py
    eda.py
    evaluation.py
    pipeline.py
    recommenders.py
    scrape_imdb.py
    utils.py
    data_processing.py
  requirements.txt
  README.md
```

## Quickstart
1. **Create a venv & install deps**
   ```bash
   python -m venv .venv && source .venv/bin/activate   # (Windows) .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. **Run the pipeline (scrape → clean → model)**
   ```bash
   python -m src.pipeline
   ```
3. **Launch the Streamlit app**
   ```bash
   streamlit run src/app_streamlit.py
   ```

## Notes on Scraping
- The default scraper targets IMDb Top 250 & movie pages as a demo.
- If any selector breaks (sites change markup), update CSS selectors in `scrape_imdb.py`.
- For production, prefer an official API (TMDB) and use scraping only for allowed metadata.

## Automation
- **Cron:** See `scripts/cron_example.sh`
- **Airflow:** See `dags/movie_recommender_dag.py`

## License
MIT
