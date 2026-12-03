
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Data/Retail_Sales_Cleaned.csv") 

# Standardize order status
df["Order_Status"] = (
    df["Order_Status"].astype(str).str.strip().str.title()
)

# Count orders by status
status_analysis = df["Order_Status"].value_counts()

print("ORDER STATUS ANALYSIS")
print(status_analysis)

# Calculate percentages
status_percentage = (
    df["Order_Status"].value_counts(normalize=True) * 100
)

print("\nORDER STATUS PERCENTAGE")
print(status_percentage)
print('==============================================================')
print('highest Orders :',status_analysis.idxmax())
print('lowest orders :',status_analysis.idxmin())
print("Completed Percentage:", status_percentage["Completed"])
print('Cancelled orders :',status_percentage['Cancelled'])
print('==============================================================')

plt.figure(figsize=(9, 5))

plt.bar(status_analysis.index, status_analysis.values)

plt.title("Order Status Analysis")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("Matplotlib/order_status_analysis.png")
plt.show()