# 📰 News Headline Scraper

## 📌 Project Overview
This project is a simple **web scraper** built in Python that automatically collects the latest news headlines from a public website and saves them into a text file.  
It demonstrates the use of **HTTP requests**, **HTML parsing**, and **data extraction**.

---

## 🛠 Tools & Libraries
- Python 3  
- [Requests](https://pypi.org/project/requests/) – for fetching web pages  
- [BeautifulSoup4](https://pypi.org/project/beautifulsoup4/) – for parsing HTML  

---

## 🚀 How It Works
1. Sends an HTTP `GET` request to the news website.  
2. Parses the page using BeautifulSoup.  
3. Extracts `<h2>` tags (headlines).  
4. Saves all collected headlines to `headlines.txt`.  

---

## 📂 Files in Repo
- `news_scraper.py` → Python script to scrape headlines  
- `headlines.txt` → Output file with scraped headlines  
- `README.md` → Documentation for the project  

---

## ▶️ Usage
Clone the repository:
```bash
git clone https://github.com/<your-username>/news-headline-scraper.git
cd news-headline-scraper
