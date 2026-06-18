'''import pandas as pd

df = pd.read_csv("data/reliance.csv")

print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())
print(df.shape)
print(df.columns)'''

import pandas as pd

df = pd.read_csv("data/reliance.csv")

print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())

print("\nBasic Statistics:")
print(df.describe())