import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = {
    'Movie': [
        'Avengers',
        'Iron Man',
        'Captain America',
        'Batman',
        'Superman',
        'Spider-Man',
        'Doctor Strange',
        'Thor'
    ],
    'Genre': [
        'Action Superhero Marvel',
        'Action Superhero Marvel',
        'Action Superhero Marvel',
        'Action Superhero DC',
        'Action Superhero DC',
        'Action Superhero Marvel',
        'Fantasy Action Marvel',
        'Fantasy Action Marvel'
    ]
}

df = pd.DataFrame(movies)

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(df['Genre'])

similarity = cosine_similarity(tfidf_matrix)

def recommend(movie_name):
    if movie_name not in df['Movie'].values:
        print("Movie not found!")
        return

    index = df[df['Movie'] == movie_name].index[0]
    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("Recommended Movies:\n")

    for i in scores[1:6]:
        print(df.iloc[i[0]]['Movie'])

movie = input("Enter Movie Name: ")
recommend(movie)