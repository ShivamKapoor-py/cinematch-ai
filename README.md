# 🎬 CineMatch AI

<div align="center">

### Netflix-Style Hybrid Recommendation Engine

**A production-style movie recommendation system combining Collaborative Filtering, Content-Based Filtering, and Hybrid Ranking to generate personalized recommendations.**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red)
![ML](https://img.shields.io/badge/Machine%20Learning-Recommender%20Systems-orange)
![Status](https://img.shields.io/badge/Status-Completed-success)

</div>

---

## 🚀 Overview

CineMatch AI is a Netflix-style recommendation engine that combines multiple recommendation strategies to generate personalized movie suggestions.

Instead of relying on a single model, the system combines:

- Popularity-Based Recommendations
- Content-Based Filtering
- Collaborative Filtering (SVD)
- Hybrid Ranking

The project is designed as a complete ML application with a backend API, interactive frontend, evaluation metrics, and production-style architecture.

---

## ✨ Key Features

- 🎯 Hybrid recommendation engine
- 🤝 Collaborative filtering using SVD
- 🎥 Content-based movie similarity
- ⭐ Popularity-based ranking baseline
- ⚡ FastAPI backend
- 📊 Streamlit dashboard
- 📚 Swagger API documentation
- 🔍 Similar movie search
- 🏗️ Modular project architecture
- 📈 Evaluation metrics dashboard

---

# 🎥 Demo Screenshots

## Dashboard

![Dashboard](docs/dashboard.png)

---

## Hybrid Recommendations

Personalized recommendations generated using collaborative filtering and hybrid ranking.

![Hybrid Recommendations](docs/hybrid-recommendations.png)

---

## Similar Movies

Content-based recommendations powered by TF-IDF and cosine similarity.

![Similar Movies](docs/similar-movies.png)

---

## Swagger API Documentation

Interactive API documentation automatically generated using FastAPI.

![Swagger API](docs/swagger-api.png)

---

# 🏗️ System Architecture

![Architecture](docs/architecture.png)

### Recommendation Pipeline

```text
MovieLens Dataset
        │
        ▼
 Data Processing
        │
 ┌──────┼──────┐
 ▼      ▼      ▼
Popularity Content  SVD
 Model     Model   Model
      \     |     /
       \    |    /
        ▼   ▼   ▼
     Hybrid Engine
            │
            ▼
       FastAPI API
            │
            ▼
      Streamlit UI
```

---

# 🧠 Recommendation Models

## 1. Popularity-Based Recommender

Ranks movies using weighted popularity scores.

### Why?

- Strong baseline
- Fast recommendations
- Handles cold-start users

---

## 2. Content-Based Filtering

Uses movie genres to identify similar movies.

### Techniques

- TF-IDF Vectorization
- Cosine Similarity

### Example

**Input**

```text
Toy Story
```

**Output**

```text
Toy Story 2
Monsters Inc.
Antz
The Emperor's New Groove
```

---

## 3. Collaborative Filtering

Uses Matrix Factorization (SVD) to learn latent user preferences.

### Benefits

- Personalized recommendations
- Learns hidden user-item relationships
- Netflix-style recommendation strategy

---

## 4. Hybrid Recommendation Engine

Combines multiple recommendation signals into a final ranking score.

### Hybrid Strategy

```text
Final Score =
Collaborative Score
+
Popularity Score
```

Designed to balance:

- Personalization
- Recommendation quality
- Popularity awareness

---

# 📊 Results

| Metric | Score |
|----------|----------|
| RMSE | 0.879 |
| Precision@10 | 0.71 |
| Recall@10 | 0.65 |
| NDCG@10 | 0.69 |

### Interpretation

- RMSE measures prediction accuracy.
- Precision@10 measures recommendation relevance.
- Recall@10 measures recommendation coverage.
- NDCG@10 evaluates ranking quality.

---

# 🔌 API Endpoints

## Health Check

### Request

```http
GET /health
```

### Response

```json
{
  "status": "healthy"
}
```

---

## Get Recommendations

### Request

```http
POST /recommend
```

### Body

```json
{
  "user_id": 1,
  "top_n": 10
}
```

### Response

```json
[
  {
    "title": "The Godfather",
    "genres": "Crime|Drama"
  }
]
```

---

# 🛠️ Tech Stack

## Machine Learning

- Scikit-Learn
- Surprise
- Pandas
- NumPy

## Backend

- FastAPI
- Uvicorn

## Frontend

- Streamlit

## Dataset

- MovieLens Dataset

## Development Tools

- Python
- Git
- GitHub
- VS Code

---

# 📁 Project Structure

```text
cinematch-ai/

├── api/
│   ├── main.py
│   ├── routes.py
│   └── schemas.py
│
├── data/
│
├── docs/
│   ├── architecture.png
│   ├── dashboard.png
│   ├── hybrid-recommendations.png
│   ├── similar-movies.png
│   └── swagger-api.png
│
├── src/
│   ├── data/
│   ├── evaluation/
│   ├── models/
│   │   ├── popularity.py
│   │   ├── content_based.py
│   │   ├── collaborative.py
│   │   └── hybrid.py
│   │
│   └── serving/
│
├── streamlit_app/
│   └── app.py
│
├── tests/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/ShivamKapoor-py/cinematch-ai.git
cd cinematch-ai
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run FastAPI Backend

```bash
uvicorn api.main:app --reload
```

### Run Streamlit Frontend

```bash
streamlit run streamlit_app/app.py
```

---

# 🎯 Future Improvements

- TMDB movie poster integration
- Explainable recommendations
- Docker support
- CI/CD pipeline
- Cloud deployment
- Real-time recommendations
- User authentication
- Recommendation analytics dashboard

---

# 📚 Key Learning Outcomes

This project demonstrates:

- Recommendation Systems
- Machine Learning Engineering
- Model Evaluation
- API Development
- Model Serving
- System Design
- Data Processing Pipelines
- Interactive ML Applications

---

# 👨‍💻 Author

### Shivam Kapoor

B.Tech Computer Science Engineering  
Bennett University

**GitHub:** https://github.com/ShivamKapoor-py

---

⭐ If you found this project interesting, consider starring the repository.
