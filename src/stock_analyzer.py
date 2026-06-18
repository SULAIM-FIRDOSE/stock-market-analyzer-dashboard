import yfinance as yf
import pandas as pd

ticker = input("Enter Stock Symbol: ")

try:
    stock = yf.Ticker(ticker)

    df = stock.history(period="1y")

    if df.empty:
        print("Invalid Stock Symbol!")
        exit()

    df["MA20"] = df["Close"].rolling(window=20).mean()

    latest_close = df["Close"].iloc[-1]
    latest_ma20 = df["MA20"].iloc[-1]

    print("\n----- STOCK ANALYSIS -----")
    print("Stock:", ticker)
    print(f"Latest Close Price: {latest_close:.2f}")
    print(f"Latest MA20: {latest_ma20:.2f}")

    if latest_close > latest_ma20:
        print("Signal: BUY")

    elif latest_close < latest_ma20:
        print("Signal: SELL")

    else:
        print("Signal: HOLD")

except Exception as e:
    print("Error:", e)