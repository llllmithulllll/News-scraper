import feedparser
import json
from datetime import datetime

rss = "http://feeds.bbci.co.uk/news/rss.xml"
output_file="todays_news.json"

def get_today_date():
    return datetime.now().date()

def fetch_rss(url):
    return feedparser.parse(url)

def filter_today_news(feed,today_date):
    today_news=[]
    for entry in feed.entries:
        if hasattr(entry,"published_parsed") and entry.published_parsed:

            article_date=datetime(*entry.published_parsed[:6]).date(
                
            )



