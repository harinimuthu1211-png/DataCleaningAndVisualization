import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("sales_data.csv")

print("Original Dataset")
print(df)

# -------------------
# Data Cleaning
# -------------------

# Handle Missing Values
df["Sales"].fillna(df["Sales"].mean(), inplace=True)

# Remove Duplicates
df = df.drop_duplicates()

# Remove Outliers using IQR

Q1 = df["Sales"].quantile(0.25)
Q3 = df["Sales"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

df = df[(df["Sales"] >= lower) & (df["Sales"] <= upper)]

print("\nCleaned Dataset")
print(df)

# -------------------
# Visualization
# -------------------

product_sales = df.groupby("Product")["Sales"].sum()

plt.figure(figsize=(6,4))
product_sales.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()