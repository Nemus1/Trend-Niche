from pydantic import BaseModel

class RedditRequest(BaseModel):
    query: str
    limit: int = 10
