import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('sales_data.csv')

sales_by_product = df.groupby('Product')['Sales'].sum()
print(sales_by_product)

sales_by_region = df.groupby('Region')['Sales'].sum()
print(sales_by_region)

sales_by_product.plot(kind='bar', color='skyblue', title='Total Sales by Product')
plt.xlabel('Product')
plt.ylabel('Total Sales')
plt.show()

sales_by_region.plot(kind='pie', autopct='%1.1f%%', title='Sales Distribution by Region')
plt.ylabel('')
plt.show()

daily_sales = df.groupby('Date')['Sales'].sum()
daily_sales.plot(kind='line', marker='o', title='Daily Sales Trend')
plt.xlabel('Date')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.show()
