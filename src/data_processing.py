import pandas as pd
from .config import DATA_RAW, DATA_PROCESSED
from .db import init_db, get_engine

def clean():
    movies = pd.read_csv(DATA_RAW / "movies_raw.csv")
    cast = pd.read_csv(DATA_RAW / "cast_raw.csv") if (DATA_RAW / "cast_raw.csv").exists() else pd.DataFrame(columns=['movie_id','actor_name','role'])

    # Basic cleaning
    movies.drop_duplicates(subset=['movie_id'], inplace=True)
    movies['genres'] = movies['genres'].fillna('')
    movies['summary'] = movies['summary'].fillna('')
    movies['rating'] = pd.to_numeric(movies['rating'], errors='coerce')
    movies['year'] = pd.to_numeric(movies['year'], errors='coerce')

    # Save processed
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    movies.to_csv(DATA_PROCESSED / "movies.csv", index=False)
    cast.to_csv(DATA_PROCESSED / "cast.csv", index=False)

    # Load into SQLite
    engine = init_db()
    with engine.begin() as con:
        movies.to_sql("movies", con=con, if_exists='replace', index=False)
        cast.to_sql("cast", con=con, if_exists='replace', index=False)

    return movies, cast

if __name__ == "__main__":
    clean()
    print("Processed data saved to data/processed and SQLite.")
