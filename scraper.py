import feedparser
import json
from datetime import datetime

RSS_URL = "http://feeds.bbci.co.uk/news/rss.xml"

feed = feedparser.parse(RSS_URL)

today = datetime.utcnow().date()   # RSS is usually in UTC

today_news = []

for entry in feed.entries:
    if hasattr(entry, "published_parsed") and entry.published_parsed:
        
        article_date = datetime(*entry.published_parsed[:6]).date()
        
        if article_date == today:
            news = {
                "headline": entry.title,
                "published_date": entry.published,
                "author": entry.get("author", "BBC News"),
                "link": entry.link
            }
            today_news.append(news)

# Save to JSON
with open("today_news.json", "w", encoding="utf-8") as f:
    json.dump(today_news, f, indent=4)

print(f"Found {len(today_news)} articles published today.")