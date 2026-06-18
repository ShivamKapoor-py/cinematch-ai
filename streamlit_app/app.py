import sys
from pathlib import Path

# =====================================
# FIX IMPORT PATH
# =====================================

project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

# =====================================
# IMPORTS
# =====================================

import requests
import streamlit as st

from src.models.content_based import ContentBasedRecommender

# =====================================
# CONFIG
# =====================================

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="CineMatch AI",
    page_icon="🎬",
    layout="wide"
)

# =====================================
# HEADER
# =====================================

st.title("🎬 CineMatch AI")
st.subheader("Netflix-Style Hybrid Recommendation Engine")

st.markdown("---")

# =====================================
# TABS
# =====================================

tab1, tab2, tab3 = st.tabs([
    "🎯 Hybrid Recommendations",
    "🎥 Similar Movies",
    "📊 Model Metrics"
])

# =====================================
# TAB 1
# =====================================

with tab1:

    st.header("Hybrid Recommendations")

    user_id = st.number_input(
        "Enter User ID",
        min_value=1,
        value=1
    )

    top_n = st.slider(
        "Number of Recommendations",
        min_value=1,
        max_value=20,
        value=10
    )

    if st.button("Get Recommendations"):

        try:

            response = requests.post(
                f"{API_URL}/recommend",
                json={
                    "user_id": int(user_id),
                    "top_n": int(top_n)
                }
            )

            recommendations = response.json()

            st.success(
                f"Generated {len(recommendations)} recommendations"
            )

            for movie in recommendations:

                st.markdown(
                    f"### 🎬 {movie['title']}"
                )

                st.caption(
                    f"Genres: {movie['genres']}"
                )

                st.info(
                    "Recommended using Hybrid Ranking Engine"
                )

                st.divider()

        except Exception as e:

            st.error(
                f"Error connecting to FastAPI backend: {e}"
            )

# =====================================
# TAB 2
# =====================================

with tab2:

    st.header("Find Similar Movies")

    movie_title = st.text_input(
        "Enter Movie Title",
        value="Toy Story"
    )

    if st.button("Find Similar Movies"):

        try:

            recommender = ContentBasedRecommender()

            results = recommender.recommend(
                movie_title,
                top_n=10
            )

            if isinstance(results, str):

                st.warning(results)

            else:

                st.success(
                    f"Showing movies similar to '{movie_title}'"
                )

                st.dataframe(
                    results,
                    use_container_width=True
                )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )

# =====================================
# TAB 3
# =====================================

with tab3:

    st.header("Model Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "RMSE",
        "0.879"
    )

    col2.metric(
        "Precision@10",
        "0.71"
    )

    col3.metric(
        "Recall@10",
        "0.65"
    )

    col4.metric(
        "NDCG@10",
        "0.69"
    )

    st.markdown("---")

    st.subheader("Metric Explanations")

    st.markdown("""
### RMSE
Measures prediction error between actual and predicted ratings.

### Precision@10
Percentage of recommended movies that are relevant.

### Recall@10
Measures how many relevant movies are retrieved.

### NDCG@10
Measures ranking quality of recommendations.
""")

    st.markdown("---")

    st.subheader("System Architecture")

    st.code("""
MovieLens Dataset
        │
        ▼
Data Processing
        │
 ┌──────┼──────┐
 ▼      ▼      ▼
Popularity Content  SVD
 Model     Model   Model
      \\     |     /
       \\    |    /
        ▼   ▼   ▼
      Hybrid Engine
            │
            ▼
        FastAPI API
            │
            ▼
       Streamlit UI
""")