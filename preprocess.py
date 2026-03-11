import pandas as pd

def load_data():
    
    movies = pd.read_csv("data/movies.csv")
    ratings = pd.read_csv("data/ratings.csv")
    
    data = pd.merge(ratings, movies, on="movieId")
    
    return data