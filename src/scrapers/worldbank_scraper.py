from urllib import response

import requests


def fetch_population_data():
    url = "https://api.worldbank.org/v2/country/KE/indicator/SP.POP.TOTL?format=json"
   
    response = requests.get(url)
    response.raise_for_status()

    return response.json()[1]