import os
import openai


openai.api_key = os.getenv("OPENAI_API_KEY")


def summarize_topics(niche: str, topics: list[str]):
    prompt = f"""
You are a trend analyst. Given the niche "{niche}" and the following raw topics:


{topics}


1. Extract the 8–12 most relevant topics.
2. Group them into 3–5 content pillars.
3. Suggest 3–5 content formats suitable for social media.


Return JSON with keys: topics, pillars, suggested_formats.
"""


    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )


    return eval(response.choices[0].message["content"])