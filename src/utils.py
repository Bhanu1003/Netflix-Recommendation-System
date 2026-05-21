import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")

FALLBACK_IMAGE = "https://via.placeholder.com/300x450/141414/FFFFFF?text=No+Poster"


def fetch_poster(movie_name):
    try:
        name = movie_name.lower().replace(":", "").replace("-", " ").split('(')[0].strip()

        # 🔹 Try MOVIE search
        url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={name}"
        data = requests.get(url, timeout=5).json()

        if data.get("results"):
            for result in data["results"][:5]:  # 🔥 check top 5 matches
                poster_path = result.get("poster_path")
                if poster_path:
                    return f"https://image.tmdb.org/t/p/w500{poster_path}"

        # 🔹 Try TV search
        url = f"https://api.themoviedb.org/3/search/tv?api_key={API_KEY}&query={name}"
        data = requests.get(url, timeout=5).json()

        if data.get("results"):
            for result in data["results"][:5]:
                poster_path = result.get("poster_path")
                if poster_path:
                    return f"https://image.tmdb.org/t/p/w500{poster_path}"

        return FALLBACK_IMAGE

    except:
        return FALLBACK_IMAGE