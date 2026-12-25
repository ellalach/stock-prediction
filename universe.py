import pandas as pd

prices=pd.read_parquet("prices.parquet")
prices=prices.sort_values(["ticker", "date"]) #sort by ticker and date

prices["dollar_volume"]=prices["close"]*prices["volume"] 
prices["avg_dollar_volume"]=prices.groupby("ticker")["dollar_volume"].transform(lambda s: s.rolling(60).mean()) #calculate 60-day rolling average of dollar volume for each ticker

spy_dates=prices[prices["ticker"]=="SPY"]["date"]
spy_dates=spy_dates[spy_dates>="2012-01-01"]

week=spy_dates.dt.to_period("W") #labels each date with the week it belongs to
week_ends=spy_dates.groupby(week).max() #last trading day in each week

weekly=prices[prices["date"].isin(week_ends)] #filter prices to only include the last trading day of each week

members=pd.read_csv("sp_500_historical_components.csv", parse_dates=["date"])
rename={"FB":"META", "GOOG":"GOOGL"} #rename tickers to match yfinance naming conventions

pieces=[]
for day in week_ends:
    row=members[members["date"]<=day]["tickers"].iloc[-1] #get the most recent S&P 500 components for each week
    names=set()
    for ticker in row.split(","):
        clean=((ticker.strip().split(" ")[0]).replace(".", "-"))
        names.add(rename.get(clean, clean))

    today=weekly[(weekly["date"]==day)&(weekly["ticker"].isin(names))]
    pieces.append(today.nlargest(100, "avg_dollar_volume")) #get the 100 most liquid stocks for each week

universe=pd.concat(pieces, ignore_index=True)
universe.to_parquet("universe.parquet")
