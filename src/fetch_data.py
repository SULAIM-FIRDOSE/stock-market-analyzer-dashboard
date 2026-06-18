import yfinance as yf

stock = yf.Ticker("RELIANCE.NS")

data = stock.history(period="1y")

data.to_csv("data/reliance.csv")

print("Data saved successfully!")
print(data.head())