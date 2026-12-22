import pandas as pd
import yfinance as yf

directory = "ellalach/stock-prediction/sp_500_historical_components.csv"
df = pd.read_csv(directory, parse_dates=["date"])
recent_date = df[df["date"] >= "2012-01-01"]
tickers = set()
for row in recent_date:
    for ticker in recent_date["ticker"].split(","):
        tickers.add(ticker.replace("'", "").replace("[", "").replace("]", "").strip())

print(tickers)