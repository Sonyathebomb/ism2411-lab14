# --- Exercise 1: Inspect ---
import pandas as pd
df = pd.read_csv("data/messy_sales.csv")
df.info()
df.isnull().sum()

# Incorrect data type for unit price should be stored as float64.
# Quantity should be stored as a interger type instead of float64.
# Customer ID is missing values.x

# --- Exercise 2: Standarize column names ---
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# --- Exercise 3 ---
print("Shape before:", df.shape)

df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

df.dropna(subset=["order_id","order_date"], inplace=True)

print("Shape after:", df.shape)
print("\nMissing values after cleaning:")
print(df[["order_id", "order_date", "quantity_sold"]].isnull().sum())