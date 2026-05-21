import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from src.database import get_popularity


# 🎬 Hybrid Recommendation (Content + Popularity)
def hybrid_recommend(title, df, cosine_sim, top_n=5):
    title = title.strip().lower()

    # Make case-insensitive match
    df['title_lower'] = df['title'].str.lower()

    if title not in df['title_lower'].values:
        return ["Movie not found"]

    idx = df[df['title_lower'] == title].index[0]

    sim_scores = cosine_sim[idx]

    # Handle DB failure safely
    try:
        pop_scores = get_popularity(df)
    except:
        pop_scores = np.zeros(len(df))

    # Combine scores
    final_scores = 0.6 * sim_scores + 0.4 * pop_scores

    ranked = np.argsort(final_scores)[::-1]

    results = []
    for i in ranked:
        if i != idx:
            results.append(df.iloc[i]['title'])
        if len(results) == top_n:
            break

    return results


# 🔍 NLP / Semantic Search Recommendation
def recommend_by_query(query, model, embeddings, df, top_n=5):
    query = query.strip()

    query_embedding = model.encode([query])

    scores = cosine_similarity(query_embedding, embeddings)[0]

    top_indices = scores.argsort()[::-1]

    results = []
    for i in top_indices:
        title = df.iloc[i]['title']
        if title not in results:
            results.append(title)
        if len(results) == top_n:
            break

    return results