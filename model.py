import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

def create_similarity_matrix(data):

    movie_matrix = data.pivot_table(index='userId', columns='title', values='rating')

    movie_matrix = movie_matrix.fillna(0)

    similarity = cosine_similarity(movie_matrix.T)

    similarity_df = pd.DataFrame(similarity, index=movie_matrix.columns, columns=movie_matrix.columns)

    return similarity_df