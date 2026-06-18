import yfinance as yf
from datetime import datetime

ticker = input("Enter Stock Symbol: ")

stock = yf.Ticker(ticker)

df = stock.history(period="1y")

if df.empty:
    print("Invalid Stock Symbol!")
    exit()

df["MA20"] = df["Close"].rolling(window=20).mean()

latest_close = df["Close"].iloc[-1]
latest_ma20 = df["MA20"].iloc[-1]

if latest_close > latest_ma20:
    signal = "BUY"
elif latest_close < latest_ma20:
    signal = "SELL"
else:
    signal = "HOLD"

report = f"""
STOCK ANALYSIS REPORT
=====================

Stock: {ticker}

Date: {datetime.now()}

Latest Close Price: {latest_close:.2f}

Latest MA20: {latest_ma20:.2f}

Signal: {signal}
"""

filename = f"reports/{ticker}_report.txt"

with open(filename, "w") as file:
    file.write(report)

print("Report saved successfully!")
print("Location:", filename)