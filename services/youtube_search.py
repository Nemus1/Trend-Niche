from googleapiclient.discovery import build
import os


YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")


def fetch_youtube_topics(niche: str):
    if not YOUTUBE_API_KEY:
        return []


    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)


    request = youtube.search().list(
        q=niche,
        part="snippet",
        type="video",
        maxResults=10
    )
    response = request.execute()


    topics = [item["snippet"]["title"] for item in response.get("items", [])]
    return topics