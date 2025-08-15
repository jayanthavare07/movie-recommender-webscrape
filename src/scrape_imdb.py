"""Lightweight IMDb scraper for educational/demo use.
Check site TOS & robots.txt before scraping. Update selectors if markup changes.
"""
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from tqdm import tqdm
import pandas as pd
from .utils import PoliteSession
from .config import MAX_MOVIES

IMDB_BASE = "https://www.imdb.com"
IMDB_TOP250 = "https://www.imdb.com/chart/top"

def parse_top250(html: str):
    soup = BeautifulSoup(html, "html.parser")
    rows = soup.select("table[data-caller-name='chart-top250movie'] tr")
    out = []
    for r in rows:
        a = r.select_one("td.titleColumn a")
        if not a:
            continue
        title = a.get_text(strip=True)
        url = urljoin(IMDB_BASE, a.get("href", "").split('?')[0])
        year_el = r.select_one("span.secondaryInfo")
        year = None
        if year_el and year_el.text:
            try:
                year = int(year_el.text.strip("() "))
            except:
                year = None
        rating_el = r.select_one("td.ratingColumn.imdbRating strong")
        rating = float(rating_el.get('title', '0').split()[0]) if rating_el else None
        out.append(dict(title=title, url=url, year=year, rating=rating))
    return pd.DataFrame(out)

def parse_movie_page(html: str):
    soup = BeautifulSoup(html, "html.parser")
    # Title
    title = None
    t1 = soup.select_one("h1[data-testid='hero-title-block__title']")
    if t1:
        title = t1.get_text(strip=True)
    # Genres
    genres = [e.get_text(strip=True) for e in soup.select("a[href*='/search/title/?genres=']")]
    genres = list(dict.fromkeys(genres))  # unique preserve order
    genres_str = ",".join(genres) if genres else None
    # Summary
    sum_el = soup.select_one("span[data-testid='plot-xl']") or soup.select_one("span[data-testid='plot-l']") or soup.select_one("span[data-testid='plot']")
    summary = sum_el.get_text(strip=True) if sum_el else None
    # Cast (first ~10)
    cast = []
    for c in soup.select(".ipc-metadata-list__item:has(a[href*='/name/'])")[:10]:
        actor = c.select_one("a[href*='/name/']")
        role = c.select_one(".ipc-metadata-list-item__content-container span")
        if actor:
            cast.append((actor.get_text(strip=True), role.get_text(strip=True) if role else None))
    return dict(title=title, genres=genres_str, summary=summary, cast=cast)

def scrape(limit: int = MAX_MOVIES, session: PoliteSession | None = None):
    session = session or PoliteSession()
    r = session.get(IMDB_TOP250)
    r.raise_for_status()
    top = parse_top250(r.text)
    if limit:
        top = top.head(limit)
    # Visit movie pages
    movies = []
    cast_rows = []
    for _, row in tqdm(top.iterrows(), total=len(top), desc="Scraping movies"):
        url = row['url']
        rr = session.get(url)
        if rr.status_code != 200:
            continue
        details = parse_movie_page(rr.text)
        movie_id = url.strip('/').split('/')[-1]  # ttXXXX
        movies.append({
            'movie_id': movie_id,
            'title': details.get('title') or row['title'],
            'year': row['year'],
            'genres': details.get('genres'),
            'rating': row['rating'],
            'summary': details.get('summary'),
            'url': url
        })
        for actor, role in details.get('cast', []):
            cast_rows.append({'movie_id': movie_id, 'actor_name': actor, 'role': role})
    movies_df = pd.DataFrame(movies)
    cast_df = pd.DataFrame(cast_rows)
    return movies_df, cast_df

if __name__ == "__main__":
    m, c = scrape(limit=50)
    m.to_csv("data/raw/movies_raw.csv", index=False)
    c.to_csv("data/raw/cast_raw.csv", index=False)
    print("Saved data/raw/movies_raw.csv and data/raw/cast_raw.csv")
