import streamlit as st
import pandas as pd
from src.recommenders import ContentBasedRecommender
from src.config import DATA_PROCESSED, TOP_N_RECS

st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="wide")

st.title("🎬 Movie Recommender (Scraped Data)")
st.write("Type a movie you like and get similar recommendations.")

@st.cache_data(show_spinner=False)
def load_movies():
    return pd.read_csv(DATA_PROCESSED / "movies.csv")

movies = load_movies()
if movies.empty:
    st.warning("No processed data found. Run the pipeline first: `python -m src.pipeline`." )
else:
    model = ContentBasedRecommender().fit(movies)
    query = st.text_input("Enter a movie title", value=movies['title'].iloc[0] if not movies.empty else "")
    top_n = st.slider("How many recommendations?", 5, 20, TOP_N_RECS)
    if query:
        recs = model.recommend_similar(query, top_n=top_n)
        if recs.empty:
            st.info("No close matches found. Try a different title.")
        else:
            for _, r in recs.iterrows():
                st.markdown(f"### {r['title']} ({int(r['year']) if pd.notna(r['year']) else 'N/A'})")
                st.write(f"Genres: {r['genres'] or 'N/A'} | IMDb rating: {r['rating'] if pd.notna(r['rating']) else 'N/A'}")
                st.write(f"[IMDb link]({r['url']})")
                st.write("---")
