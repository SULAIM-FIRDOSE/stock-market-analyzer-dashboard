import matplotlib

matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/reliance.csv")

plt.figure(figsize=(10,5))

plt.plot(df["Close"])

plt.title("Reliance Closing Price (1 Year)")
plt.xlabel("Trading Days")
plt.ylabel("Closing Price (₹)")

plt.savefig("reports/reliance_chart.png")

print("Chart saved successfully!")