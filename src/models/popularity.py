import pandas as pd


def get_popular_movies(
    ratings_path="data/raw/ratings.csv",
    movies_path="data/raw/movies.csv",
    min_ratings=50,
    top_n=10
):
    ratings = pd.read_csv(ratings_path)
    movies = pd.read_csv(movies_path)

    movie_stats = (
        ratings
        .groupby("movieId")
        .agg(
            avg_rating=("rating", "mean"),
            num_ratings=("rating", "count")
        )
        .reset_index()
    )

    movie_stats = movie_stats[
        movie_stats["num_ratings"] >= min_ratings
    ]

    C = movie_stats["avg_rating"].mean()
    m = movie_stats["num_ratings"].quantile(0.90)
    
    movie_stats["popularity_score"] = (
        (movie_stats["num_ratings"] /
         (movie_stats["num_ratings"] + m))
        * movie_stats["avg_rating"]
    ) + (
        (m /
         (movie_stats["num_ratings"] + m))
        * C
    )

    recommendations = (
        movie_stats
        .sort_values(
            by="popularity_score",
            ascending=False
        )
        .merge(movies, on="movieId")
    )

    return recommendations.head(top_n)


if __name__ == "__main__":
    top_movies = get_popular_movies()

    print("\nTop Popular Movies:\n")
    print(
        top_movies[
            [
                "title",
                "avg_rating",
                "num_ratings",
                "popularity_score"
            ]
        ]
    )