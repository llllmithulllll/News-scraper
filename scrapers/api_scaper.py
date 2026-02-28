import requests


def scrape_api(url):

    r = requests.get(url)

    data = r.json()

    news = []


    if "results" in data:

        for item in data["results"]:

            news.append({
                "title": item.get("title"),
                "author": item.get("authors"),
                "date": item.get("published_at")
            })

    return news