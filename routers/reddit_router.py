from fastapi import APIRouter
from models.reddit_models import RedditRequest
from services.reddit_service import RedditService

router = APIRouter()
service = RedditService()

@router.post("/search")
def reddit_search(payload: RedditRequest):
    return service.search(payload.query, payload.limit)
