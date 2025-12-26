from google_play_scraper import reviews
import pandas as pd
from datetime import datetime

def fetch_reviews(app_id, count=500):
    result, _ = reviews(
        app_id,
        lang='en',
        country='in',
        count=count
    )

    data = []
    for r in result:
        data.append({
            "date": r['at'].date(),
            "content": r['content']
        })

    df = pd.DataFrame(data)
    df.to_csv("data/raw_reviews.csv", index=False)

if __name__ == "__main__":
    fetch_reviews("in.swiggy.android")
