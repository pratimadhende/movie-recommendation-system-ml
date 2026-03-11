def recommend_movies(movie_name, similarity_df):
    
    if movie_name not in similarity_df.columns:
        return "Movie not found in dataset or Enter movie released year"

    similar_scores = similarity_df[movie_name].sort_values(ascending=False)

    recommendations = similar_scores.iloc[1:6]

    return recommendations