import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Data/Retail_sales_Cleaned.csv')

print(df.head())

print('Shape ' ,df.shape)
print('Columns ' ,df.columns)
print(df.info())
print(df.describe())

print('============================================')
Status_Count = df['Order_Status'].value_counts()
print(Status_Count)

calculate_percentage = df['Order_Status'].value_counts(normalize=True)* 100
print('Status ', calculate_percentage)

print('======================================================')

completed_df = df[df['Order_Status']=='completed']
print(df['Order_Status'].unique())
print(df['Order_Status'].value_counts(dropna=False))
print(df['Order_Status'].dtype)
print(df[['Order_ID','Order_Status']].head(10))

print("DataFrame rows:", len(df))

print("Completed count:")
print((df["Order_Status"] == "Completed").sum())

print("Status values:")
print(df["Order_Status"].unique())

completed_df = df.loc[
    df["Order_Status"] == "Completed"
].copy()

print("Filtered rows:", len(completed_df))

for value in df["Order_Status"].unique():
    print(repr(value))

print('Completed rows', len(completed_df))

total_revenue = completed_df['Revenue'].sum()
total_profit = completed_df['Profit'].sum()

print('total_revenue',total_revenue)
print('total_profit', total_revenue)

print("Average Revenue:", completed_df["Revenue"].mean())

print("Median Revenue:", completed_df["Revenue"].median())

print('=============================')

print(completed_df[
    ["Revenue", "Cost", "Profit"]
].head(10))

print("Revenue total:", completed_df["Revenue"].sum())
print("Cost total:", completed_df["Cost"].sum())
print("Profit total:", completed_df["Profit"].sum())

product_sales = completed_df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Total_Profit=("Profit", "sum")
)

product_sales = product_sales.sort_values(
    by="Total_Revenue",
    ascending=False
)

print(product_sales)
print('Highest revenue product = ',product_sales['Total_Revenue'].max())
print(product_sales["Total_Profit"].idxmax())

print('Highest Profit product = ',product_sales['Total_Profit'].max())
print(product_sales["Total_Profit"].idxmax())

print('Best Seller product = ',product_sales['Total_Quantity'].max())
print(product_sales['Total_Quantity'].idxmax())

print('#############################################################')

top_5 = product_sales.sort_values(
    by="Total_Revenue",
    ascending=False
).head(5)



plt.bar(
    top_5.index,
    top_5["Total_Revenue"]
)

plt.title("Top 5 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.savefig('Matplotlib/Product_Revenue.png')
plt.show()