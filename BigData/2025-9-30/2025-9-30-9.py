import pandas as pd
movie = pd.read_csv('./BigData/2025-9-30/movie.csv')
movie2 = movie[['movie_title', 'imdb_score', 'budget']]
print(movie2.head())