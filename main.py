from fastapi import FastAPI
from app.routers import trends


app = FastAPI(
    title="Trend & Niche Discovery Service",
    version="0.1.0",
    description="MVP for trend discovery and topic summarization"
)


app.include_router(trends.router)
app.include_router(trends_router, prefix="/trends", tags=["Google Trends"])
app.include_router(youtube_router, prefix="/youtube", tags=["YouTube Search"])
app.include_router(reddit_router, prefix="/reddit", tags=["Reddit Search"])


@app.get("/")
def root():
    return {"message": "Trend & Niche Discovery Service is running"}