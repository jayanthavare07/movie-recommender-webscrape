from pathlib import Path

# Paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"
MODELS_DIR = PROJECT_ROOT / "models"
REPORTS_DIR = PROJECT_ROOT / "reports" / "figures"
DB_PATH = PROJECT_ROOT / "data" / "movies.sqlite"

# Scraping
DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/119.0 Safari/537.36"
}
REQUEST_DELAY_SECONDS = 1.0  # be polite
MAX_MOVIES = 300  # limit for demo runs

# Recommender settings
TFIDF_MAX_FEATURES = 20000
TOP_N_RECS = 10
