# Multi-Source News Scraper

A modular Python web scraping project that collects news headlines, authors, and publication dates from multiple websites using different scraping techniques such as RSS parsing, REST APIs, dynamic DOM scraping with Selenium (undetected-chromedriver), and static HTML parsing with BeautifulSoup.

This project demonstrates how to design a configurable scraper architecture that supports multiple website types using a single unified workflow.

## Features

* Scrapes news from multiple sources
* Supports RSS feeds using feedparser
* Supports REST APIs using requests
* Supports dynamic websites using Selenium with undetected-chromedriver
* Supports static HTML parsing using BeautifulSoup
* Config-based site management using JSON
* Saves scraped data in JSON format
* Modular and extensible scraper design

## Technologies Used

* Python
* feedparser
* requests
* BeautifulSoup4
* Selenium
* undetected-chromedriver
* JSON

## Project Structure

```
web_scraping/
│
├── main.py
├── sites.json
├── saver.py
├── README.md
├── .gitignore
│
├── scrapers/
│   ├── rss_scraper.py
│   ├── api_scraper.py
│   ├── dom_scraper.py
│   ├── html_scraper.py
│
└── news.json
```

## Supported Scraping Methods

| Type        | Method             | Library       |
| ----------- | ------------------ | ------------- |
| RSS Feed    | XML parsing        | feedparser    |
| API         | JSON request       | requests      |
| Dynamic DOM | Browser automation | Selenium + UC |
| Static HTML | HTML parsing       | BeautifulSoup |

## How It Works

1. List of websites is stored in `sites.json`
2. Each site has a type (rss / api / dom / html)
3. `main.py` reads the config file
4. Correct scraper is selected automatically
5. Data is collected in a list
6. Results are saved to `news.json`

## Installation

Create virtual environment

```
python -m venv .venv
```

Activate
