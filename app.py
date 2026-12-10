import os
import pickle
import requests
import streamlit as st
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

API_KEY = os.getenv("fb9dfba73144b9a510f65c864e19c45a")  # or temporarily: API_KEY = "your_new_key_here"
PLACEHOLDER = "https://placehold.co/500x750?text=No+Poster"

session = requests.Session()
retries = Retry(total=5, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
session.mount("https://", HTTPAdapter(max_retries=retries))
session.headers.update({"User-Agent": "Mozilla/5.0"})


@st.cache_data(show_spinner=False)
def _get_poster(movie_id):
    r = session.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}",
        params={"api_key": 'fb9dfba73144b9a510f65c864e19c45a'},
        timeout=10
    )
    r.raise_for_status()
    poster_path = r.json().get("poster_path")
    if not poster_path:
        raise ValueError("no poster")
    return "https://image.tmdb.org/t/p/w500" + poster_path


def fetch_poster(movie_id):
    try:
        return _get_poster(movie_id)
    except Exception:
        return PLACEHOLDER


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    names, posters = [], []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        posters.append(fetch_poster(movie_id))
        names.append(movies.iloc[i[0]].title)
    return names, posters


st.header('Movie Recommender System')
movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    names, posters = recommend(selected_movie)
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            st.image(poster)