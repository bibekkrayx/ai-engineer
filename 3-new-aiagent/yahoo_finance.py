import yfinance as yf

def get_stock_price(ticker_symbol: str) -> str:
    try:
        stock = yf.Ticker(ticker_symbol.upper())
        price = stock.fast_info["last_price"]
        currency = stock.fast_info["currency"]
        return f"Stock: {ticker_symbol.upper()} | Currency: {currency} | Price: {price}"
    except Exception as e:
        print(f"Error: {ticker_symbol}: {e}")
        return "ERROR"

if __name__ == "__main__":
    print(get_stock_price("TSLA"))