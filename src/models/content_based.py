import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ContentBasedRecommender:

    def __init__(self,
                 movies_path="data/raw/movies.csv"):

        self.movies = pd.read_csv(movies_path)

        self.movies["genres"] = (
            self.movies["genres"]
            .str.replace("|", " ", regex=False)
        )

        self.vectorizer = TfidfVectorizer()

        self.genre_matrix = (
            self.vectorizer.fit_transform(
                self.movies["genres"]
            )
        )

        self.similarity_matrix = cosine_similarity(
            self.genre_matrix
        )

    def recommend(self,
                  movie_title,
                  top_n=10):

        matches = self.movies[
            self.movies["title"]
            .str.contains(
                movie_title,
                case=False,
                na=False
            )
        ]

        if matches.empty:
            return f"Movie '{movie_title}' not found."

        idx = matches.index[0]

        similarity_scores = list(
            enumerate(
                self.similarity_matrix[idx]
            )
        )

        similarity_scores = sorted(
            similarity_scores,
            key=lambda x: x[1],
            reverse=True
        )

        similarity_scores = similarity_scores[
            1:top_n + 1
        ]

        movie_indices = [
            i[0]
            for i in similarity_scores
        ]

        return self.movies.iloc[
            movie_indices
        ][["title", "genres"]]


if __name__ == "__main__":

    recommender = (
        ContentBasedRecommender()
    )

    recommendations = (
        recommender.recommend(
            "Toy Story",
            top_n=10
        )
    )

    print("\nRecommendations:\n")
    print(recommendations)