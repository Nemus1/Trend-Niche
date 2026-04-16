from pydantic import BaseModel

class YouTubeRequest(BaseModel):
    query: str
    max_results: int = 10
