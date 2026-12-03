import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Data/Retail_Sales_Cleaned.csv')

df['Region'] = df['Region'].str.strip().str.title()

completed_df = df[df['Order_Status']=='Completed']


region_Sales = completed_df.groupby('Region').agg(
    Total_Orders = ('Order_ID', 'count'),
    Total_Revenue = ("Revenue" , "sum"),
    Total_Quantity = ('Quantity', 'sum'),
    Total_Profit = ('Profit', 'sum')
)

region_Sales = region_Sales.sort_values(by= 'Total_Revenue' ,ascending=False
)

print(region_Sales)

plt.bar(region_Sales.index,
        region_Sales['Total_Revenue'])

plt.title('Region_Wise_Sales')
plt.xlabel('Region')
plt.ylabel('Total_Revenue')

plt.savefig('Matplotlib/Region_Wise_Sales')

plt.show()


