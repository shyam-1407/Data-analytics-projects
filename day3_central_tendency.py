import pandas as pd

import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv('Data/Retail_Sales_Cleaned.csv')

print(df["Order_Status"].value_counts())
print(df["Order_Status"].unique())

df["Order_Status"] = (
    df["Order_Status"]
    .astype(str)
    .str.strip()
    .str.title()
)

completed_sales = df[
    df["Order_Status"] == "Completed"
].copy()

print("Completed rows:", len(completed_sales))

print("Mean Revenue:", completed_sales["Revenue"].mean())
print("Median Revenue:", completed_sales["Revenue"].median())
print("Mode Quantity:", completed_sales["Quantity"].mode())
print("Variance:", completed_sales["Revenue"].var())
print("Standard Deviation:", completed_sales["Revenue"].std())

print('Q1',completed_sales['Revenue'].quantile(.25))
print('Q2',completed_sales['Revenue'].quantile(.5))
print("Q3",completed_sales['Revenue'].quantile(.75))
print('minimum',completed_sales['Revenue'].min())
print('Maximum',completed_sales['Revenue'].max())

correlation = completed_sales[['Quantity','Revenue','Unit_Price','Profit']].corr()
print(correlation)


correlation = completed_sales[
    ["Quantity", "Revenue", "Unit_Price", "Profit"]
].corr()

#plt.figure(figsize=(10,8))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Retail Sales Correlation Heatmap")
plt.tight_layout()

plt.savefig("Matplotlib/correlation_heatmap.png")
plt.show()