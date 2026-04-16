from fastapi import APIRouter
from models.youtube_models import YouTubeRequest
from services.youtube_service import YouTubeService

router = APIRouter()
service = YouTubeService()

@router.post("/search")
def youtube_search(payload: YouTubeRequest):
    return service.search(payload.query, payload.max_results)
