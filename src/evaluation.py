import numpy as np
import pandas as pd

def rmse(y_true, y_pred):
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    return float(np.sqrt(np.mean((y_true - y_pred) ** 2)))

def precision_at_k(recommended: list[str], relevant: set[str], k: int = 10):
    rec_k = recommended[:k]
    hits = sum(1 for m in rec_k if m in relevant)
    return hits / max(k, 1)

def recall_at_k(recommended: list[str], relevant: set[str], k: int = 10):
    rec_k = recommended[:k]
    hits = sum(1 for m in rec_k if m in relevant)
    return hits / max(len(relevant), 1)

def leave_one_out_eval(model, interactions: pd.DataFrame, movies_df: pd.DataFrame, top_n: int = 10):
    """Very simple LOO for item-item recommenders: for each user, hide one item and measure hit@k.
    interactions: user_id, movie_id
    """
    hits = 0
    total = 0
    for uid, grp in interactions.groupby('user_id'):
        if len(grp) < 2:
            continue
        hidden = grp.sample(1, random_state=42)['movie_id'].iloc[0]
        # pick a visible item and recommend similar
        visible = grp[grp['movie_id'] != hidden]['movie_id'].iloc[0]
        # model should have a method recommend_for_item(movie_id, top_n)
        recs = model.recommend_for_item(visible, top_n=top_n)
        rec_ids = set(movies_df.loc[recs.index, 'movie_id'])
        hits += 1 if hidden in rec_ids else 0
        total += 1
    return {'hit_rate@{}'.format(top_n): hits / max(total, 1)}
