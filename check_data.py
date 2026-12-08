
import pandas as pd

df = pd.read_csv(
    "data/Sample - Superstore.csv",
    encoding="cp1252"
)

print("Dataset loaded successfully!")

print("Rows and columns:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())
