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
print(len(week_ends), len(weekly)) #check that the number of weeks matches the number of rows in weekly prices
