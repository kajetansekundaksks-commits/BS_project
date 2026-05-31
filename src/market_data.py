import yfinance as yf
from datetime import datetime


def get_stock_price(ticker):
    stock = yf.Ticker(ticker)
    hist = stock.history(period="1d")

    if hist.empty:
        raise ValueError(f"No price data found for {ticker}")

    return float(hist["Close"].iloc[-1])


def get_option_chain(ticker, expiration=None):
    stock = yf.Ticker(ticker)

    expirations = stock.options
    if not expirations:
        raise ValueError(f"No options expirations found for {ticker}")

    if expiration is None:
        expiration = expirations[0]

    chain = stock.option_chain(expiration)

    return {
        "expiration": expiration,
        "calls": chain.calls,
        "puts": chain.puts,
    }


def years_to_expiration(expiration_date):
    expiry = datetime.strptime(expiration_date, "%Y-%m-%d")
    today = datetime.today()

    days = (expiry - today).days
    return max(days / 365, 1 / 365)