from pydantic import BaseModel

class TrendRequest(BaseModel):
    keyword: str
