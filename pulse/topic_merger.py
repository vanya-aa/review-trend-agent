import openai

openai.api_key = "YOUR_API_KEY"

def merge_topics(topic, existing_topics):
    prompt = f"""
    You are an AI taxonomy agent.

    Existing topics:
    {existing_topics}

    New topic:
    {topic}

    If the new topic matches an existing one, return the existing topic.
    Else, return the new topic.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()
