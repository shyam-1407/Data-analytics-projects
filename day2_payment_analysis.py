
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Data/Retail_Sales_Cleaned.csv")

# Standardize payment method
df["Payment_Method"] = (
    df["Payment_Method"].astype(str).str.strip().str.title()
)

# Payment method analysis
payment_analysis = df.groupby("Payment_Method").agg(
    Total_Orders=("Order_ID", "count")
)

payment_analysis = payment_analysis.sort_values(
    by="Total_Orders",
    ascending=False
)

print("PAYMENT METHOD ANALYSIS")
print(payment_analysis)

print('====================================================')

print('Highest payment',payment_analysis['Total_Orders'].idxmax())
print('Lowest payment',payment_analysis['Total_Orders'].idxmin())
print('total orders ',payment_analysis['Total_Orders'].sum())
print("UPI Orders:", payment_analysis.loc["Upi", "Total_Orders"])
print('Total Payment method',payment_analysis["Total_Orders"].count())

print('====================================================')

plt.figure(figsize=(9, 5))

plt.bar(
    payment_analysis.index,
    payment_analysis["Total_Orders"]
)

plt.title("Payment Method Popularity")
plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")

plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("Matplotlib/payment_method_analysis.png")
plt.show()