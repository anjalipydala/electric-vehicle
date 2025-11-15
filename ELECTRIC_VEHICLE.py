import pandas as pd

#load the dataset
df =pd.read_csv(r"C:\Users\ANJU\Downloads\Electric Vehicle Sales by State in India.csv")
print(df.columns)
#clean up column names
df.columns = df.columns.str.strip()
print("columns:",df.columns.tolist())
print(df.head())
#display the dataset
print(df.head())
print(df.tail())
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns



# -------------------------------------
# Step 1: Define assumed values
selling_price = 1000000   # ₹10 lakh
cost_price = 800000       # ₹8 lakh
profit_per_vehicle = selling_price - cost_price

# -------------------------------------
# Step 2: Calculate revenue, cost, and profit
df['Revenue'] = df['EV_Sales_Quantity'] * selling_price
df['Cost'] = df['EV_Sales_Quantity'] * cost_price
df['Profit'] = df['EV_Sales_Quantity'] * profit_per_vehicle

# -------------------------------------
# Step 3: Grouped profit and sales
profit_by_month = df.groupby('Month_Name')['Profit'].sum().sort_index()
profit_by_year = df.groupby('Year')['Profit'].sum()
profit_by_state = df.groupby('State')['Profit'].sum().sort_values(ascending=False)
sales_rate_by_year = df.groupby('Year')['EV_Sales_Quantity'].sum()

# -------------------------------------
# Step 4: Which vehicle is sold more
vehicle_sales = df.groupby('Vehicle_Class')['EV_Sales_Quantity'].sum().sort_values(ascending=False)
most_sold_vehicle = vehicle_sales.idxmax()

print("\nMost Sold Vehicle Type:", most_sold_vehicle)
print("\nSales by Vehicle Type:\n", vehicle_sales)

# -------------------------------------
# Step 5: Visualizations

plt.figure(figsize=(10,6))
sns.barplot(x=profit_by_month.index, y=profit_by_month.values, palette='viridis')
plt.title("Profit per Month")
plt.xlabel("Month")
plt.ylabel("Total Profit (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,6))
sns.barplot(x=profit_by_year.index, y=profit_by_year.values, palette='cool')
plt.title("Profit by Year")
plt.xlabel("Year")
plt.ylabel("Total Profit (₹)")
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,8))
sns.barplot(y=profit_by_state.index, x=profit_by_state.values, palette='crest')
plt.title("State-wise Profit")
plt.xlabel("Total Profit (₹)")
plt.ylabel("State")
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,6))
sns.lineplot(x=sales_rate_by_year.index, y=sales_rate_by_year.values, marker='o')
plt.title("Sales Rate by Year")
plt.xlabel("Year")
plt.ylabel("EV Units Sold")
plt.tight_layout()
plt.show()

# Visualization for Vehicle Sales
plt.figure(figsize=(10,6))
sns.barplot(y=vehicle_sales.index, x=vehicle_sales.values, palette='mako')
plt.title("Total Sales by Vehicle Type")
plt.xlabel("EV Units Sold")
plt.ylabel("Vehicle Type")
plt.tight_layout()
plt.show()