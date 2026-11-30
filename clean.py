# Assessment Questions
# 1. The most ambiguous would be fillna, for quantity sold I would want know whether missing quantities happen randomly across all products or if they cluster around specific product category or price tier. 
# 2. They are pretty understandable and to the point.
# 3. It gave no hint of placeholder values or negative prices/revenues. It matters because it exposed how a small handful of placeholders rows heavily skewed the mean far above the median.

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

# --- Exercise 4: Fix types ---

df["order_date"] = pd.to_datetime(
    df["order_date"].astype(str).str.strip(),
    format="mixed",
    errors="coerce"
)
print("Dates that become NaT:", df["order_date"].isnull().sum())

df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("\nUpdated data types:")
print(df.dtypes)
# --- Exercise 5: Check Duplicates ---
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after:", df.shape)

# --- Exercise 6: Describe ---
df.describe()
# There is a really high max in quantity_sold and revenue: the extreme max in quantity sold also cause a extreme max in revenue
# The min values for unit_price and revenue are negative. Shows refunds and where money is to be kept.
# The mean and median are far apart in quantity sold and revenue: The occasional bulk orders skew the average upward while typical single orders stay much smaller

# --- Exercise 7: Save ---
df.to_csv("data/clean_sales.csv", index=False)

df_reloaded = pd.read_csv("data/clean_sales.csv")
print("--- RELOADED WITHOUT PARSE_DATES ---")
df_reloaded.info()

df_clean = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("\n--- RELOADED WITH PARSE_DATES ---")
df_clean.info()
