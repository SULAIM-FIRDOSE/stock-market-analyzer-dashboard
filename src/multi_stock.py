import yfinance as yf

ticker = input("Enter Stock Symbol: ")

stock = yf.Ticker(ticker)

data = stock.history(period="1y")

print(data.head())

print("\nTotal Records:", len(data))