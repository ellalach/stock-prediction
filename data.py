import pandas as pd
import yfinance as yf

directory = "sp_500_historical_components.csv"

df = pd.read_csv(directory, parse_dates=["date"])
recent_date = df[df["date"] >= "2012-01-01"]
tickers = set()

for row in recent_date["tickers"]:
    for ticker in row.split(","):
        tickers.add((ticker.strip().split(" ")[0]).replace(".", "-"))
tickers.add("SPY") #add fund to track S&P 500 index performance as a whole
tickers=sorted(tickers)

pieces = []
length=len(tickers) #length for testing, change to len(tickers) for full run

for i in range(0, length, 50): #open file in batches of 50 tickers to avoid memory issues
    batch=tickers[i:i+50]
    raw=yf.download(batch, start="2010-01-01", end="2026-12-24", auto_adjust=False)
    small=raw[["Close", "Adj Close", "Volume"]]
    long=small.stack(level="Ticker").reset_index()
    long.columns=["date", "ticker", "close", "adj_close", "volume"]
    long=long.dropna(subset=["close"]) #clean data of any missing values
    pieces.append(long)

prices=pd.concat(pieces, ignore_index=True)
prices.to_parquet("prices.parquet")
failed=sorted(set(tickers)-set(prices["ticker"]))
