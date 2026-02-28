import json

from scrapers.rss_scraper import scrape_rss
from scrapers.api_scaper import scrape_api
from scrapers.dom_scraper import scrape_dom
from scrapers.html_scraper import scrape_html

import subprocess

from saver import save_news


with open("sites.json") as f:
    sites = json.load(f)


all_news = []


for site in sites:

    print("Scraping", site["name"])

    try:
        

        if site["type"] == "rss":
            data = scrape_rss(site["url"])

        elif site["type"] == "api":
            data = scrape_api(site["url"])

        elif site["type"] == "dom":
            data = scrape_dom(site["url"])

        elif site["type"] == "html":
            data = scrape_html(site["url"])

        else:
            data = []

        all_news.extend(data)
    except Exception as e:
        print("Error scraping",e)


save_news(all_news)

print("Done")

print("Scarping Done, Launching UI...")
subprocess.run(
    ["python", "-m", "streamlit", "run", "ui.py"],
    shell=True
)