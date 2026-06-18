import pandas as pd

from src.models.collaborative import CollaborativeRecommender


class HybridRecommender:

    def __init__(self):

        self.movies = pd.read_csv(
            "data/raw/movies.csv"
        )

        self.ratings = pd.read_csv(
            "data/raw/ratings.csv"
        )

        self.collab = CollaborativeRecommender()

        self.popularity = (
            self.ratings
            .groupby("movieId")
            .agg(
                avg_rating=("rating", "mean"),
                num_ratings=("rating", "count")
            )
            .reset_index()
        )

        self.popularity["popularity_score"] = (
            self.popularity["avg_rating"]
            * self.popularity["num_ratings"]
        )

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

        recommendations = []

        for movie_id in unseen_movies["movieId"]:

            svd_score = (
                self.collab.model
                .predict(
                    user_id,
                    movie_id
                ).est
            )

            pop_row = self.popularity[
                self.popularity["movieId"]
                == movie_id
            ]

            if len(pop_row) > 0:
                pop_score = (
                    pop_row[
                        "popularity_score"
                    ].values[0]
                )
            else:
                pop_score = 0

            final_score = (
                0.8 * svd_score
                +
                0.2 * (
                    pop_score / 100
                )
            )

            recommendations.append(
                (
                    movie_id,
                    final_score
                )
            )

        recommendations.sort(
            key=lambda x: x[1],
            reverse=True
        )

        top_movies = recommendations[:top_n]

        movie_ids = [
            movie_id
            for movie_id, _
            in top_movies
        ]

        result = self.movies[
            self.movies["movieId"]
            .isin(movie_ids)
        ]

        return result[
            ["title", "genres"]
        ]


if __name__ == "__main__":

    recommender = HybridRecommender()

    results = (
        recommender
        .recommend_for_user(1)
    )

    print("\nHybrid Recommendations:\n")

    print(results)