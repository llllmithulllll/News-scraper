import requests
from bs4 import BeautifulSoup


def scrape_html(url):

    r = requests.get(url)

    soup = BeautifulSoup(r.text, "html.parser")

    news = []

    posts = soup.find_all("h3")

    for p in posts:

        title = p.get_text().strip()

        news.append({
            "title": title,
            "author": None,
            "date": None
        })

    return news