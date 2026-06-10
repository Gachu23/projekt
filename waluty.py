import requests
import numpy as np

LANG_TO_CURRENCY = {
    "de": "EUR",
    "fr": "EUR",
    "es": "EUR",
    "it": "EUR",
    "en": "USD",
    "cs": "CZK",
    "uk": "UAH",
    "pl": "PLN"
}

def rates(lang):
    currency = LANG_TO_CURRENCY.get(lang)

    url = "https://api.nbp.pl/api/exchangerates/tables/A/?format=json"
    response = requests.get(url)
    
    rates = response.json()[0]["rates"]

    codes = np.array([item["code"] for item in rates])
    mid = np.array([item["mid"] for item in rates])

    index = np.where(codes == currency)[0]
    if len(index) == 0:
        return currency, None
    
    return currency, float(mid[index[0]])
