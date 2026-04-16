from fastapi import APIRouter
from pydantic import BaseModel
from app.services.google_trends import fetch_google_trends
from app.services.youtube_search import fetch_youtube_topics
from app.services.reddit_fetcher import fetch_reddit_topics
from app.services.llm_summarizer import summarize_topics


router = APIRouter(prefix="/trends", tags=["trends"])


class TrendRequest(BaseModel):
    niche: str


@router.post("/")
async def get_trends(request: TrendRequest):
    niche = request.niche


    google_topics = fetch_google_trends(niche)
    youtube_topics = fetch_youtube_topics(niche)
    reddit_topics = fetch_reddit_topics(niche)


    raw_topics = google_topics + youtube_topics + reddit_topics


    summary = summarize_topics(niche, raw_topics)


    return {
        "niche": niche,
        "topics": summary["topics"],
        "pillars": summary["pillars"],
        "suggested_formats": summary["suggested_formats"]
    }