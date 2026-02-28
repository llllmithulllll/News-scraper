import feedparser
from datetime import datetime

def scrape_rss(url):
    feed = feedparser.parse(url)

    news=[]

    for entry in feed.entries:
        title = entry.get("title")
        author = entry.get("author","Unknown")

        date = None

        if hasattr(entry,"published_parsed"):
            date = datetime(*entry.published_parsed[:6]).isoformat()

            news.append({
                "title": title,
                "author": author,
                "date": date
            })
        return news