import pandas as pd

df = pd.read_csv('Data/Retail_sales_Raw_day1.csv')

print(df)
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
print(df.isnull().sum())

print(df.duplicated().sum())

print(df['Region'].unique())
print(df['Category'].unique())
print(df['Order_Status'].unique())

print(df.drop_duplicates())
print(df.duplicated().sum())

df['Customer_ID'] = df['Customer_ID'].fillna('UNKNOWN')
df['City'] = df['City'].fillna('UNKNOWN')
df['Discount_Percent'] = df['Discount_Percent'].fillna('UNKNOWN')
df['Payment_Method'] = df['Payment_Method'].fillna('UNKNOWN')


df['Order_Date'] = pd.to_datetime(df['Order_Date']) 

print(df["Discount_Percent"].dtype)
print(df["Discount_Percent"].unique()) 

df["Discount_Percent"] = pd.to_numeric(
    df["Discount_Percent"], errors="coerce"
)

df["Discount_Percent"] = df["Discount_Percent"].fillna(0)

df['Revenue'] = (df['Quantity']*df['Unit_Price']*(1-df['Discount_Percent']/ 100))
#df["Revenue"] = (df["Quantity"] * df["Unit_Price"] *(1 - df["Discount_Percent"] / 100))

df['Cost'] = df['Quantity']*df['Unit_Price']
df['Profit'] = df['Revenue']-df['Cost']

print(df.shape)

print(df.isnull().sum())

print(df.duplicated().sum())

print(df.head())

print('=======================================')

print("Shape:", df.shape)

print("Duplicates:", df.duplicated().sum())

print("\nMissing values:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)

print("\nFinal data:")
print(df[["Quantity", "Unit_Price",
          "Unit_Cost", "Discount_Percent",
          "Revenue", "Cost", "Profit"]].head())

print('====================================')

# Remove duplicates
df = df.drop_duplicates()

# Convert discount to numeric
df["Discount_Percent"] = pd.to_numeric(
    df["Discount_Percent"], errors="coerce"
).fillna(0)

# Calculate Revenue
df["Revenue"] = (
    df["Quantity"] * df["Unit_Price"] *
    (1 - df["Discount_Percent"] / 100)
)

# Calculate Cost
df["Cost"] = df["Quantity"] * df["Unit_Cost"]

# Calculate Profit
df["Profit"] = df["Revenue"] - df["Cost"]

# Verify
print("Shape:", df.shape)
print("Duplicates:", df.duplicated().sum())

print(df[[
    "Quantity", "Unit_Price", "Unit_Cost",
    "Discount_Percent", "Revenue", "Cost", "Profit"
]].head())

df.to_csv('data/Retail_Sales_Cleaned.csv',index=False)