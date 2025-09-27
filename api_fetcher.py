# api_fetcher.py
import requests
from datetime import datetime
from config import RAPIDAPI_KEY, RAPIDAPI_HOST

RAPIDAPI_URL = "https://yahoo-finance-real-time1.p.rapidapi.com/stock/get-options?symbol=WOOF&lang=en-US&region=US"

headers = {
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": RAPIDAPI_HOST
}


def fetch_stock_data():
    """
    Fetch stock data from Rapid API and extract relevant fields
    """
    response = requests.get(RAPIDAPI_URL, headers=headers)

    # ADD THIS LINE TO DEBUG
    print("Raw API response:", response.text)

    data = response.json()

    if "optionChain" in data and data["optionChain"]["result"]:
        quote = data["optionChain"]["result"][0]["quote"]
        stock_info = {
            "symbol": quote.get("symbol"),
            "name": quote.get("longName"),
            "price": quote.get("regularMarketPrice"),
            "high": quote.get("regularMarketDayHigh"),
            "low": quote.get("regularMarketDayLow"),
            "time": datetime.utcfromtimestamp(quote.get("regularMarketTime")).strftime('%Y-%m-%d %H:%M:%S')
        }
        return stock_info
    else:
        return None


# test
if __name__ == "__main__":
    print(fetch_stock_data())
