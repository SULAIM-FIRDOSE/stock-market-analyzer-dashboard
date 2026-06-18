import matplotlib

matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/reliance.csv")

# Calculate 20-Day Moving Average
df["MA20"] = df["Close"].rolling(window=20).mean()

print(df[["Close", "MA20"]].tail())

plt.figure(figsize=(12,6))

plt.plot(df["Close"], label="Close Price")
plt.plot(df["MA20"], label="20-Day Moving Average")

plt.title("Reliance Stock Price vs MA20")
plt.xlabel("Trading Days")
plt.ylabel("Price (₹)")

plt.legend()

plt.savefig("reports/reliance_ma20.png")

print("Moving Average chart saved successfully!")