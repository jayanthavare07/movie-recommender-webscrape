import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import TruncatedSVD
from dataclasses import dataclass

@dataclass
class ContentBasedRecommender:
    max_features: int = 20000
    vectorizer: TfidfVectorizer | None = None
    tfidf_matrix = None
    movies_df: pd.DataFrame | None = None

    def fit(self, movies_df: pd.DataFrame):
        self.movies_df = movies_df.copy()
        # Build a text field combining genres, title, and summary (lightweight demo)
        text = (
            self.movies_df['title'].fillna('') + ' ' +
            self.movies_df['genres'].fillna('') + ' ' +
            self.movies_df['summary'].fillna('')
        )
        self.vectorizer = TfidfVectorizer(max_features=self.max_features, stop_words='english')
        self.tfidf_matrix = self.vectorizer.fit_transform(text)
        return self

    def recommend_similar(self, title: str, top_n: int = 10):
        if self.movies_df is None or self.tfidf_matrix is None:
            raise RuntimeError("Model not fitted.")
        mask = self.movies_df['title'].str.lower() == title.lower()
        if not mask.any():
            # fallback to contains
            mask = self.movies_df['title'].str.lower().str.contains(title.lower())
        if not mask.any():
            return pd.DataFrame(columns=['title','score'])
        idx = mask[mask].index[0]
        sims = cosine_similarity(self.tfidf_matrix[idx], self.tfidf_matrix).ravel()
        top_idx = np.argsort(-sims)[1:top_n+1]  # exclude self
        return self.movies_df.iloc[top_idx][['title','genres','rating','year','url']].assign(score=sims[top_idx])

@dataclass
class SVDCollabRecommender:
    n_components: int = 64
    model: TruncatedSVD | None = None
    item_factors: np.ndarray | None = None
    movie_index: dict | None = None
    movies_df: pd.DataFrame | None = None

    def fit(self, ratings_df: pd.DataFrame, movies_df: pd.DataFrame):
        # Expect ratings_df with columns: user_id, movie_id, rating
        self.movies_df = movies_df
        # Map movie_id to index
        self.movie_index = {mid: i for i, mid in enumerate(movies_df['movie_id'])}
        user_index = {uid: i for i, uid in enumerate(ratings_df['user_id'].unique())}
        rows = ratings_df['user_id'].map(user_index).to_numpy()
        cols = ratings_df['movie_id'].map(self.movie_index).to_numpy()
        vals = ratings_df['rating'].to_numpy()
        mat = csr_matrix((vals, (rows, cols)), shape=(len(user_index), len(self.movie_index)))
        self.model = TruncatedSVD(n_components=min(self.n_components, min(mat.shape)-1))
        item_embeddings = self.model.fit_transform(mat.T)  # items x k
        self.item_factors = item_embeddings / (np.linalg.norm(item_embeddings, axis=1, keepdims=True) + 1e-9)
        return self

    def recommend_for_item(self, movie_id: str, top_n: int = 10):
        if self.item_factors is None or self.movie_index is None:
            raise RuntimeError("Model not fitted.")
        idx = self.movie_index.get(movie_id)
        if idx is None:
            return pd.DataFrame(columns=['title','score'])
        sims = self.item_factors @ self.item_factors[idx]
        order = np.argsort(-sims)
        order = [i for i in order if i != idx][:top_n]
        out = self.movies_df.iloc[order][['title','genres','rating','year','url']].copy()
        out['score'] = sims[order]
        return out.reset_index(drop=True)
