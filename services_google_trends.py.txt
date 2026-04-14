from pytrends.request import TrendReq


def fetch_google_trends(niche: str):
    pytrends = TrendReq(hl="en-US", tz=360)
    pytrends.build_payload([niche], cat=0, timeframe="now 7-d")


    related_queries = pytrends.related_queries()


    if niche not in related_queries:
        return []


    rising = related_queries[niche].get("rising")
    if rising is None:
        return []


    topics = rising["query"].tolist()
    return topics[:10]