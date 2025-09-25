import requests
from bs4 import BeautifulSoup

# URL of a news website (you can change to any free/public one)
url = "https://www.bbc.com/news"

try:
    # Send GET request with headers (to mimic a real browser)
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)

    # Check status
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")

        # Extract headlines (BBC uses <h2> for headlines)
        headlines = soup.find_all("h2")

        # Save to text file
        with open("headlines.txt", "w", encoding="utf-8") as f:
            for idx, headline in enumerate(headlines, start=1):
                text = headline.get_text(strip=True)
                if text:  # only non-empty headlines
                    f.write(f"{idx}. {text}\n")

        print("✅ Headlines scraped and saved to headlines.txt")

    else:
        print(f"❌ Failed to fetch page. Status code: {response.status_code}")

except Exception as e:
    print("⚠️ Error:", e)
