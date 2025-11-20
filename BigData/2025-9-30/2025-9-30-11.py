import pandas as pd
movie = pd.read_csv('./BigData/2025-9-30/movie.csv')
movie2 = movie[['movie_title', 'imdb_score', 'budget']]
imdbs = movie2.nlargest(100, 'imdb_score').nsmallest(5, 'budget')
print(imdbs)