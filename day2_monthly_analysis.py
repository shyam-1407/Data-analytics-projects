
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("Data/Retail_Sales_Cleaned.csv")

# 2. Convert dates
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# 3. Standardize order status
df["Order_Status"] = (
    df["Order_Status"].astype(str).str.strip().str.title()
)

# 4. Create a NEW DataFrame
completed_sales = df.loc[
    df["Order_Status"] == "Completed"
].copy()

# 5. Verify data
print("Completed orders:", len(completed_sales))
print("\nFirst 5 completed orders:")
print(completed_sales[["Order_ID", "Order_Date", "Revenue"]].head())

# 6. Extract month
completed_sales["Month"] = (
    completed_sales["Order_Date"].dt.to_period("M")
)

# 7. Monthly analysis
monthly_sales = completed_sales.groupby("Month").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Revenue=("Revenue", "sum"),
    Total_Profit=("Profit", "sum")
)

print("\nMONTHLY SALES ANALYSIS")
print(monthly_sales)

print('==================================')
# Highest revenue month
print("Highest Revenue Month:")
print(monthly_sales["Total_Revenue"].idxmax())

# Lowest revenue month
print("Lowest Revenue Month:")
print(monthly_sales["Total_Revenue"].idxmin())

# Highest profit month
print("Highest Profit Month:")
print(monthly_sales["Total_Profit"].idxmax())

# Total yearly revenue
print("Total Yearly Revenue:")
print(monthly_sales["Total_Revenue"].sum())
print('==================================')
# 8. Create chart
plt.figure(figsize=(12, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales["Total_Revenue"],
    marker="o"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue")

plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("Matplotlib/monthly_revenue.png")
plt.show()
