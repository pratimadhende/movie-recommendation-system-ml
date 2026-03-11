from src.preprocess import load_data
from src.model import create_similarity_matrix
from src.recommend import recommend_movies

data = load_data()

similarity_df = create_similarity_matrix(data)

movie = input("Enter movie name: ")

print(recommend_movies(movie, similarity_df))