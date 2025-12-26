import openai
import json

openai.api_key = "YOUR_API_KEY"

def extract_topic(review):
    prompt = f"""
    You are an AI agent analyzing app reviews.
    Extract the main issue/request as a short topic.

    Review: "{review}"

    Return only the topic text.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()
