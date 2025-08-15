import pandas as pd
import matplotlib.pyplot as plt
from .config import DATA_PROCESSED, REPORTS_DIR

def run_eda():
    movies = pd.read_csv(DATA_PROCESSED / "movies.csv")
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    # Ratings distribution
    plt.figure()
    movies['rating'].dropna().hist(bins=20)
    plt.title('Ratings Distribution')
    plt.xlabel('Rating')
    plt.ylabel('Count')
    plt.savefig(REPORTS_DIR / "ratings_distribution.png", bbox_inches='tight')

    # Top genres
    g = (movies['genres'].str.get_dummies(sep=',').sum().sort_values(ascending=False).head(15))
    plt.figure()
    g.plot(kind='bar')
    plt.title('Top Genres (count across movies)')
    plt.xlabel('Genre')
    plt.ylabel('Count')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "top_genres.png", bbox_inches='tight')

if __name__ == "__main__":
    run_eda()
    print("EDA figures saved to reports/figures.")
