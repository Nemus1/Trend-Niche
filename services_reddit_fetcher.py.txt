import praw
import os


def fetch_reddit_topics(niche: str):
    if not os.getenv("REDDIT_CLIENT_ID"):
        return []


    reddit = praw.Reddit(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        user_agent="trend_service"
    )


    subreddit = reddit.subreddit("all")
    posts = subreddit.search(niche, limit=10)


    return [post.title for post in posts]