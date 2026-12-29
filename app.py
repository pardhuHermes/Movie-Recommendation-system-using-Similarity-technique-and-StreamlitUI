import streamlit as st
import pickle

movies = pickle.load(open('movies.pkl','rb'))
similarity = pickle.load(open('similarities.pkl','rb'))
movie_names = movies.title

st.title("Similar Books Recommender System")
movie_input = st.selectbox('Pick a Book :',placeholder="Enter your Book",options=movie_names)

def movie_recomender(movie_input):
    movie_index = movies[movies['title'] == movie_input].index[0]
    distances = similarity[movie_index]
    result = sorted(list(enumerate(distances)),reverse = True ,key = lambda x:x[1])[1:6]
    
    for i in result:
        st.write(movies['title'].iloc[i[0]])

if st.button(label="Submit",type='primary'):
    movie_recomender(movie_input)