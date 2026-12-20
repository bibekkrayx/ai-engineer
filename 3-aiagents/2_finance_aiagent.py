# Todo: to get stock price and ticker
"""
- configure openai
- try to get stock price and ticker using prompt only
- integrate yahoo finance api
- add api as a tool to openai
-
"""
import yfinance as yf

def get_stock_price(ticker_symbol: str) -> str:
    try:
        stock = yf.Ticker(ti)