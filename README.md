# 🎬 Movie Recommender System
 
**A content-based movie recommendation engine: TMDB data → text-tag engineering → cosine similarity → live Streamlit app.**
 
🔗 **Live Demo:** [movie-recommender-system-1803.streamlit.app](https://movie-recommender-system-1803.streamlit.app/)
 
---
 
## 📌 Overview
 
With thousands of titles to choose from, finding "something similar to what I just loved" is harder than it should be. This project builds a complete recommendation pipeline that takes raw movie metadata, turns it into comparable text profiles, and returns the five most similar films for any title in a single click.
 
- **Python / Pandas:** Merged the TMDB movies and credits datasets and cleaned them into one record per film (overview, genres, keywords, cast, director).
- **NLP / Scikit-Learn:** Engineered a stemmed text "tag" for every film, converted the tags into vectors, and computed cosine similarity between all film pairs.
- **Streamlit + TMDB API:** Built an interactive web app with a searchable dropdown and poster cards, deployed live on Streamlit Community Cloud.
 
The dataset covers **4,806 movie records** (built from the TMDB 5000 Movies and Credits files), which produces a **4,806 × 4,806 similarity matrix (23M+ scores)**.
 
---
 
## 📂 Repository Structure
 
```
movie-recommender-system/
│
├── app.py                        # Streamlit app: UI, recommendation logic, TMDB poster fetching
├── movie_list.pkl                # Processed movie table (movie_id, title, tags)
├── similarity.pkl                # 4,806 x 4,806 cosine similarity matrix (float16)
├── shrink.py                     # Converts the similarity matrix to float16 to cut file size
├── test.ipynb                    # TMDB API connection test
├── tmdb_5000_movies.csv          # Source data: movie metadata
├── tmdb_5000_credits.csv         # Source data: cast and crew
├── requirements.txt              # App dependencies
├── notebook.ipynb                # Data cleaning, tag engineering, stemming, vectorisation, and similarity matrix
├── .gitignore
└── README.md
```

---

## 📄 Data Source & Credits
 
Movie data comes from the [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata). Posters are fetched from the TMDB API.
 
---

## 🛠️ Tech Stack
 
- **Data Source:** TMDB 5000 Movies & Credits (CSV)
- **Data Processing & Modelling:** Python, Pandas, NumPy, NLTK (stemming), Scikit-Learn (vectorisation, cosine similarity)
- **App & Deployment:** Streamlit, Streamlit Community Cloud
- **API:** TMDB API, Requests
- **Environment:** Jupyter Notebook, VS Code, Git/GitHub
