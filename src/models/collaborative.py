import pandas as pd

from surprise import Dataset
from surprise import Reader
from surprise import SVD
from surprise.model_selection import train_test_split


class CollaborativeRecommender:

    def __init__(self):

        self.ratings = pd.read_csv(
            "data/raw/ratings.csv"
        )

        self.movies = pd.read_csv(
            "data/raw/movies.csv"
        )

        reader = Reader(
            rating_scale=(0.5, 5.0)
        )

        data = Dataset.load_from_df(
            self.ratings[
                ["userId", "movieId", "rating"]
            ],
            reader
        )

        trainset, _ = train_test_split(
            data,
            test_size=0.2,
            random_state=42
        )

        self.model = SVD()

        self.model.fit(trainset)

    def recommend_for_user(
        self,
        user_id,
        top_n=10
    ):

        watched_movies = set(
            self.ratings[
                self.ratings["userId"] == user_id
            ]["movieId"]
        )

        unseen_movies = self.movies[
            ~self.movies["movieId"]
            .isin(watched_movies)
        ]

        predictions = []

        for movie_id in unseen_movies["movieId"]:

            predicted_rating = (
                self.model.predict(
                    user_id,
                    movie_id
                ).est
            )

            predictions.append(
                (
                    movie_id,
                    predicted_rating
                )
            )

        predictions.sort(
            key=lambda x: x[1],
            reverse=True
        )

        top_predictions = predictions[:top_n]

        recommendation_ids = [
            movie_id
            for movie_id, _
            in top_predictions
        ]

        recommendations = (
            self.movies[
                self.movies["movieId"]
                .isin(recommendation_ids)
            ]
            .copy()
        )

        return recommendations[
            ["title", "genres"]
        ]


if __name__ == "__main__":

    recommender = (
        CollaborativeRecommender()
    )

    results = (
        recommender
        .recommend_for_user(1)
    )

    print("\nRecommendations for User 1:\n")
    print(results)