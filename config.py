"""import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="key.env")      #odczytanie klucza api z pliku key.env

api_key = os.getenv("API_KEY")          #przypisanie api do zmiennej api_key
url = "https://eu.langbly.com/language/translate/v2"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}"""

url = "https://libretranslate.de/translate"

headers = {
    "Content-Type": "application/json"
}