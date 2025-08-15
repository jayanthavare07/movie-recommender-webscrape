"""Orchestrates: scrape -> clean -> EDA -> train content-based model (quick)"""
from pathlib import Path
import pandas as pd
from .scrape_imdb import scrape
from .data_processing import clean
from .eda import run_eda
from .recommenders import ContentBasedRecommender
from .config import DATA_RAW, DATA_PROCESSED, MODELS_DIR, TFIDF_MAX_FEATURES, TOP_N_RECS

def main():
    DATA_RAW.mkdir(parents=True, exist_ok=True)
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    # 1) Scrape
    movies_df, cast_df = scrape(limit=150)
    movies_df.to_csv(DATA_RAW / "movies_raw.csv", index=False)
    cast_df.to_csv(DATA_RAW / "cast_raw.csv", index=False)

    # 2) Clean + load to DB
    movies_df, cast_df = clean()

    # 3) EDA (saves figures)
    run_eda()

    # 4) Train lightweight content-based recommender and persist features
    model = ContentBasedRecommender(max_features=TFIDF_MAX_FEATURES).fit(movies_df)
    # Persist by saving the processed CSV; vectorizer/matrix can be rebuilt quickly in app.
    print("Pipeline complete. You can now run the Streamlit app.")

if __name__ == "__main__":
    main()
