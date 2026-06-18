import pandas as pd

df = pd.read_csv("data/reliance.csv")

df["MA20"] = df["Close"].rolling(window=20).mean()

latest_close = df["Close"].iloc[-1]
latest_ma20 = df["MA20"].iloc[-1]

print(f"Latest Close Price: {latest_close:.2f}")
print(f"Latest MA20: {latest_ma20:.2f}")

if latest_close > latest_ma20:
    print("Signal: BUY")

elif latest_close < latest_ma20:
    print("Signal: SELL")

else:
    print("Signal: HOLD")