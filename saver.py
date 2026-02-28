import json

def save_news(data):
    with open("news.json","w",encoding="utf-8") as f:
        json.dump(data,f,indent=4)
        