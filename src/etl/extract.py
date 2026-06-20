from scrapers.government_scraper import scrape_page
from scrapers.worldbank_scraper import fetch_population_data

def extract_data():

    web_data = scrape_page(
        "https://api.worldbank.org/v2/country/KE/indicator/SP.POP.TOTL?format=json"
    )

    api_data = fetch_population_data()

    return {
        "web_data": web_data,
        "api_data": api_data
    }