import pandas as pd
from collections import defaultdict
from agent.topic_extractor import extract_topic
from agent.topic_merger import merge_topics

df = pd.read_csv("data/raw_reviews.csv")
df['date'] = pd.to_datetime(df['date'])

topic_map = []
known_topics = []

for _, row in df.iterrows():
    raw_topic = extract_topic(row['content'])
    final_topic = merge_topics(raw_topic, known_topics)

    if final_topic not in known_topics:
        known_topics.append(final_topic)

    topic_map.append((row['date'].date(), final_topic))

trend = defaultdict(lambda: defaultdict(int))

for date, topic in topic_map:
    trend[topic][date] += 1

trend_df = pd.DataFrame(trend).fillna(0).T
trend_df.to_csv("output/trend_report.csv")
