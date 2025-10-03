import pickle
import streamlit as st
import requests
import time

st.header("Movie Recommendation System Using ML")
movies = pickle.load(open('artificats\movie_list (1).pkl' , 'rb'))
similarity = pickle.load(open('artificats\similarity.pkl' , 'rb'))

movies_list = movies['title'].values
selected_movie  = st.selectbox(
    'Select a Movie ',
    movies_list
)


def fetch_poster(movie_id):
    """Fetches the movie poster URL from TMDB API."""
    API_KEY = "8b5528aa843a737dbd397dfcd1b84434"
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
    try:
        data = requests.get(url , timeout=5)
# Raise an exception for bad status codes
        data = data.json()
        poster_path = data.get('poster_path')
        if poster_path:
            full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
            return full_path
        else :
            return "https://via.placeholder.com/500x750?text=No+Image"
    except :
        return "https://via.placeholder.com/500x750?text=Error"


def recommend(movie):
    index = movies[movies['title']==movie].index[0]
    distance = sorted(list(enumerate(similarity[index])),reverse =True , key = lambda x:x[1])
    recommend_movie_name = []
    recommend_movie_poster = []

    for i in distance[1:6] :
        movie_id  = movies.iloc[i[0]].movie_id
        recommend_movie_name.append(movies.iloc[i[0]].title)
        recommend_movie_poster.append(fetch_poster(movie_id))
        time.sleep(1)

    
    return  recommend_movie_name , recommend_movie_poster



if st.button('Show Recommendation'):
    recommend_movie_name, recommend_movie_poster = recommend(selected_movie)
    col1,col2,col3,col4,col5 =st.columns(5)
    with col1 :
        st.text(recommend_movie_name[0])
        st.image(recommend_movie_poster[0])

    with col2 :
        st.text(recommend_movie_name[1])
        st.image(recommend_movie_poster[1])

    with col3 :
        st.text(recommend_movie_name[2])
        st.image(recommend_movie_poster[2])

    with col4 :
        st.text(recommend_movie_name[3])
        st.image(recommend_movie_poster[3])

    with col5 :
        st.text(recommend_movie_name[4])
        st.image(recommend_movie_poster[4])



