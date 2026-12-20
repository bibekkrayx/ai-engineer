import json
from locale import currency

import yfinance as yf
import json

def get_market_data(ticker: str) -> str:
    try:
        dat = yf.Ticker(ticker.upper())
        price = dat.fast_info["last_price"]
        currency = dat.fast_info["currency"]
        return json.dumps({
            "ticker": ticker.upper(),
            "price": price,
            "currency": currency
        })
    except Exception as e:
        return json.dumps({
            "error": str(e)
        })

if __name__ == "__main__":
    print(get_market_data("TSLA"))