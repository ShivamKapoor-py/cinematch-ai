from fastapi import APIRouter

from api.schemas import RecommendationRequest
from src.models.hybrid import HybridRecommender

router = APIRouter()

recommender = HybridRecommender()


@router.get("/health")
def health():
    return {"status": "healthy"}


@router.post("/recommend")
def recommend(data: RecommendationRequest):

    recommendations = recommender.recommend_for_user(
        user_id=data.user_id,
        top_n=data.top_n
    )

    return recommendations.to_dict(
        orient="records"
    )