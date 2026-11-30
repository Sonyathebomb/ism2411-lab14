import pandas as pd
df = pd.read_csv("data/messy_sales.csv")
df.info()
df.isnull().sum()

# Incorrect data type for unit price should be stored as float64.
# Quantity should be stored as a interger type instead of float64.
# Customer ID is missing values.x