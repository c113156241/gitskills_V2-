import pandas as pd
movie = pd.read_csv('./BigData/2025-9-30/movie.csv')
movie2 = movie[['movie_title', 'imdb_score', 'budget']]
sortV = movie[['movie_title', 'title_year', 'imdb_score']].sort_values('title_year', ascending=False)#根據數值排序（通用排序）
print(sortV)