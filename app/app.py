import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st

# ✅ MUST BE FIRST
st.set_page_config(page_title="CineMatch AI", layout="wide")

# 🎨 Netflix Styling
st.markdown(
    """
    <style>
    .stApp {
        background-color: #141414;
        color: white;
    }

    h1, h2, h3 {
        color: white;
    }

    .movie-title {
        text-align: center;
        font-size: 14px;
        margin-top: 5px;
    }

    .block-container {
        padding-top: 2rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

from src.preprocessing import load_data
from src.embeddings import load_model, create_embeddings
from src.similarity import compute_similarity
from src.hybrid import hybrid_recommend, recommend_by_query
from src.database import log_watch
from src.utils import fetch_poster

# 🎬 TITLE + HERO
st.title("🎬 CineMatch AI")
st.markdown("### Discover movies based on your mood 🍿")

st.image(
    "https://images.unsplash.com/photo-1524985069026-dd778a71c7b4",
    use_container_width=True
)

# 🔥 CACHE
@st.cache_resource(show_spinner=False)
def load_all():
    df = load_data()
    model = load_model()
    embeddings = create_embeddings(model, df['combined'].tolist())
    cosine_sim = compute_similarity(embeddings)
    return df, model, embeddings, cosine_sim

# 🔄 LOAD
with st.spinner("Loading model... please wait ⏳"):
    df, model, embeddings, cosine_sim = load_all()

# 🎯 INPUT SECTION
st.markdown("## 🔍 Find Your Movie")

col1, col2 = st.columns(2)

with col1:
    movie = st.selectbox("🎥 Select Movie", df['title'].values)

with col2:
    search_query = st.text_input("🔍 Search by mood (e.g. dark thriller)")

# 🎯 FILTERS
col3, col4 = st.columns(2)

with col3:
    genres = df['listed_in'].str.split(', ').explode().unique()
    genre_filter = st.selectbox("🎭 Genre", ["All"] + list(genres))

with col4:
    top_n = st.slider("📊 Results", 5, 20, 10)

st.markdown("---")

# 🎬 RECOMMENDATION BUTTON
if st.button("🚀 Get Recommendations"):

    # 🧠 Get results
    if search_query.strip():
        results = recommend_by_query(search_query, model, embeddings, df, top_n)
    else:
        results = hybrid_recommend(movie, df, cosine_sim, top_n)

    # 🎭 Filter
    if genre_filter != "All":
        filtered = []
        for r in results:
            try:
                genre_text = df[df['title'] == r]['listed_in'].values[0].lower()
                if genre_filter.lower() in genre_text:
                    filtered.append(r)
            except:
                pass

        if filtered:
            results = filtered

    # ⚠️ Empty check
    if not results:
        st.warning("No recommendations found 😅 Try something else")
    else:
        st.markdown("## 🎯 Recommended For You")

        cols = st.columns(5)

        for i, r in enumerate(results):
            with cols[i % 5]:
                poster = fetch_poster(r)
                st.image(poster, width=180)
                st.markdown(f"<div class='movie-title'>{r}</div>", unsafe_allow_html=True)

    # 🗄️ DB (safe)
    try:
        log_watch(1, movie)
    except:
        pass

st.markdown("---")

# 🔥 TRENDING SECTION
st.markdown("## 🔥 Trending Now")

sample_movies = df['title'].sample(10).tolist()

cols = st.columns(5)

for i, m in enumerate(sample_movies):
    with cols[i % 5]:
        poster = fetch_poster(m)
        st.image(poster, width=180)
        st.markdown(f"<div class='movie-title'>{m}</div>", unsafe_allow_html=True)