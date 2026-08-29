import requests
from datetime import datetime
import json
import os
import time

url = "https://hacker-news.firebaseio.com/v0/topstories.json"

headers = {
    "User-Agent": "TrendPulse/1.0"
}
technology_keywords = [
    "ai", "software", "tech", "code", "computer",
    "data", "cloud", "api", "gpu", "llm"
]

worldnews_keywords = [
    "war", "government", "country", "president",
    "election", "climate", "attack", "global"
]

sports_keywords = [
    "nfl", "nba", "fifa", "sport", "game",
    "team", "player", "league", "championship"
]

science_keywords = [
    "research", "study", "space", "physics",
    "biology", "discovery", "nasa", "genome"
]

entertainment_keywords = [
    "movie", "film", "music", "netflix", "game",
    "book", "show", "award", "streaming"
]
def get_category(title):
    title = title.lower()

    if any(keyword in title for keyword in technology_keywords):
        return "technology"

    if any(keyword in title for keyword in worldnews_keywords):
        return "worldnews"

    if any(keyword in title for keyword in sports_keywords):
        return "sports"

    if any(keyword in title for keyword in science_keywords):
        return "science"

    if any(keyword in title for keyword in entertainment_keywords):
        return "entertainment"

    return None

response = requests.get(url, headers=headers)
story_ids = response.json()[:500]
print(response.status_code)
print(response.json()[:10])
print(len(story_ids))
collected_stories = {
    "technology": [],
    "worldnews": [],
    "sports": [],
    "science": [],
    "entertainment": []
}
categories = [
    "technology",
    "worldnews",
    "sports",
    "science",
    "entertainment"
]

for category_name in categories:

    for story_id in story_ids:

        if len(collected_stories[category_name]) >= 25:
            break

        story_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"

        try:
            story_response = requests.get(
                story_url,
                headers=headers,
                timeout=10
            )
        except requests.RequestException:
            print("Failed to fetch story:", story_id)
            continue

        if story_response.status_code != 200:
            print("Failed to fetch story:", story_id)
            continue

        story = story_response.json()

        category = get_category(story.get("title", ""))

        if category != category_name:
            continue

        clean_story = {
            "post_id": story.get("id"),
            "title": story.get("title"),
            "category": category,
            "score": story.get("score", 0),
            "num_comments": story.get("descendants", 0),
            "author": story.get("by"),
            "collected_at": datetime.now().isoformat()
        }

        collected_stories[category].append(clean_story)

    time.sleep(2)

print("Technology:", len(collected_stories["technology"]))
print("Worldnews:", len(collected_stories["worldnews"]))
print("Sports:", len(collected_stories["sports"]))
print("Science:", len(collected_stories["science"]))
print("Entertainment:", len(collected_stories["entertainment"]))
all_stories = []

for category in collected_stories:
    all_stories.extend(collected_stories[category])

os.makedirs("data", exist_ok=True)

today = datetime.now().strftime("%Y%m%d")
filename = f"data/trends_{today}.json"

with open(filename, "w", encoding="utf-8") as file:
    json.dump(all_stories, file, indent=4, ensure_ascii=False)

print(f"Collected {len(all_stories)} stories. Saved to {filename}")