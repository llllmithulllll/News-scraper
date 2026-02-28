# Multi-Source News Scraper

A modular Python web scraping project that collects news headlines, authors, and publication dates from multiple websites using different scraping techniques such as RSS parsing, REST APIs, dynamic DOM scraping with Selenium (undetected-chromedriver), and static HTML parsing with BeautifulSoup.

The project also includes a Streamlit-based UI dashboard that displays scraped news in a clean, card-based layout similar to a real news website.

This project demonstrates how to design a configurable scraper architecture that supports multiple website types using a single unified workflow.

## Features

* Scrapes news from multiple sources
* Supports RSS feeds using feedparser
* Supports REST APIs using requests
* Supports dynamic websites using Selenium with undetected-chromedriver
* Supports static HTML parsing using BeautifulSoup
* Config-based site management using JSON
* Saves scraped data in JSON format
* Streamlit dashboard UI for displaying headlines
* Card-based layout similar to real news websites
* Modular and extensible scraper design

## Technologies Used

* Python
* feedparser
* requests
* BeautifulSoup4
* Selenium
* Streamlit
* JSON

## Project Structure

```
web_scraping/
│
├── main.py
├── sites.json
├── saver.py
├── ui.py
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
7. Streamlit UI displays the headlines in a dashboard

## Installation

Create virtual environment

```
python -m venv .venv
```

Activate virtual environment

Windows:

```
.venv\Scripts\activate
```

Install dependencies

```
pip install feedparser requests beautifulsoup4 selenium undetected-chromedriver streamlit
```

## Run the Scraper

```
python main.py
```

## Run the UI Dashboard

```
streamlit run ui.py
```

## Example Output

```
{
  "title": "Example headline",
  "author": "Author name",
  "date": "2026-02-28"
}
```

## Notes

* sites can be added easily in sites.json
* Streamlit UI automatically shows saved headlines
* project designed for learning and demonstration purposes

## Future Improvements

* AI news summarization
* n8n automation workflow
* Email / WhatsApp notifications
* Search and filter in UI
* Pagination support
* Database storage instead of JSON

## Author

Created as a Python web scraping and automation practice project.
