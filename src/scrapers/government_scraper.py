import requests
from bs4 import BeautifulSoup


def scrape_page(url):

    try:

        response = requests.get(
            url,
            timeout=30,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        data = []

        for link in soup.find_all("a"):

            text = link.get_text(strip=True)

            if text:

                data.append({
                    "source": url,
                    "title": text
                })

        return data

    except Exception as e:

        print(f"Scraping error: {e}")

        return []