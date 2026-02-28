from selenium import webdriver
from selenium.webdriver.common.by import By

def scrape_dom(url):
    driver=webdriver.Chrome()

    driver.get(url)

    articles=driver.find_elements(By.TAG_NAME,"h2")
    news=[]

    for a in articles:
        news.append({
            "title":a.text.strip(),
            "author":None,
            "date":None
        })
    driver.quit()
    return news