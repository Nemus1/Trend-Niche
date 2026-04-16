from fastapi import APIRouter
from models.trends_models import TrendRequest
from services.google_trends_service import GoogleTrendsService

router = APIRouter()
service = GoogleTrendsService()

@router.post("/related")
def get_related_queries(payload: TrendRequest):
    return service.get_related_queries(payload.keyword)
