from scrapers.government_scraper import scrape_page


def test_scraper():

    data = scrape_page("https://books.toscrape.com")

    assert len(data) > 0