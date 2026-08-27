# import mysql.connector

# db = mysql.connector.connect(
#     host="localhost",
#     port=3307,
#     user="root",
#     password="Chinni20",
#     database="matplotlib_practice"
# )

# print("MySQL connected successfully!")


import mysql.connector
import pandas as pd
import numpy as np

db = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="Chinni20",
    database="matplotlib_practice"
)

print("MySQL connected successfully!")

query = "SELECT * FROM sales"
df = pd.read_sql(query, db)
print(df)


# total revenue each product generated 
import matplotlib.pyplot as plt
product_revenue = df.groupby("product")["revenue"].sum()
print(product_revenue)

 
# plt.bar(product_revenue.index, product_revenue.values)
# plt.xlabel("Product")
# plt.ylabel("Total Revenue")
# plt.title("Total Revenue by Product")
# plt.show()



# #  revenue by category
# category_revenue = df.groupby("category")["revenue"].sum()
# print(category_revenue)
# plt.bar(category_revenue.index, category_revenue.values)
# plt.xlabel("Category")
# plt.ylabel("Total Revenue")
# plt.title("Revenue by Category")
# plt.show()



# #Quantity sold by region
# region_quantity = df.groupby("region")["quantity"].sum()
# print(region_quantity)
# plt.bar(region_quantity.index, region_quantity.values)
# plt.xlabel("Region")
# plt.ylabel("Total Quantity Sold")
# plt.title("Quantity Sold by Region")

# plt.show() 





# # Sales over time
# df["sale_date"] = pd.to_datetime(df["sale_date"])
# daily_revenue = df.groupby("sale_date")["revenue"].sum()
# print(daily_revenue)
# plt.plot(daily_revenue.index, daily_revenue.values)
# plt.xlabel("Date")
# plt.ylabel("Revenue")
# plt.title("Revenue Over Time")
# plt.xticks(rotation=45)
# plt.show()



# # Convert sale_date into a date
# df["sale_date"] = pd.to_datetime(df["sale_date"])
# # Calculate revenue for each date
# daily_revenue = df.groupby("sale_date")["revenue"].sum()
# print(daily_revenue)
# # Create line chart
# plt.plot(daily_revenue.index, daily_revenue.values)
# plt.xlabel("Date")
# plt.ylabel("Revenue")
# plt.title("Revenue Over Time")
# plt.xticks(rotation=45)
# plt.show()




# # Revenue by category
# category_revenue = df.groupby("category")["revenue"].sum()
# print(category_revenue)
# # Pie chart
# plt.pie(
#     category_revenue.values,
#     labels=category_revenue.index,
#     autopct="%1.1f%%"
# )
# plt.title("Revenue Share by Category")
# plt.show()



# # Quantity vs Revenue

# plt.scatter(df["quantity"], df["revenue"])
# plt.xlabel("Quantity Sold")
# plt.ylabel("Revenue")
# plt.title("Quantity vs Revenue")
# plt.show()



# # Top 5 products by revenue
# product_revenue = df.groupby("product")["revenue"].sum()
# top_products = product_revenue.sort_values(ascending=False).head(5)
# print(top_products)
# plt.bar(top_products.index, top_products.values)
# plt.xlabel("Product")
# plt.ylabel("Total Revenue")
# plt.title("Top 5 Products by Revenue")
# plt.xticks(rotation=45)
# plt.show()




# comparison = df[df["region"].isin(["North", "South"])]
# comparison = comparison.groupby(["product", "region"])["revenue"].sum().unstack()
# print(comparison)

# import numpy as np
# x = np.arange(len(comparison.index))
# width = 0.35
# plt.bar(x - width/2, comparison["North"], width, label="North")
# plt.bar(x + width/2, comparison["South"], width, label="South")
# plt.xlabel("Product")
# plt.ylabel("Revenue")
# plt.title("North vs South Revenue by Product")
# plt.xticks(x, comparison.index)
# plt.legend()
# plt.show()




# # North vs South quantity comparison
# comparison = df[df["region"].isin(["North", "South"])]
# comparison = comparison.groupby(
#     ["product", "region"]
# )["quantity"].sum().unstack()
# print(comparison)



# x = np.arange(len(comparison.index))
# width = 0.35
# plt.bar(x - width/2, comparison["North"], width, label="North")
# plt.bar(x + width/2, comparison["South"], width, label="South")
# plt.xlabel("Product")
# plt.ylabel("Quantity Sold")
# plt.title("North vs South Quantity by Product")
# plt.xticks(x, comparison.index)
# plt.legend()
# plt.show()



# Compare 3 regions

comparison = df.groupby(
    ["product", "region"]
)["revenue"].sum().unstack()

print(comparison)

x = np.arange(len(comparison.index))
width = 0.25

plt.bar(x - width, comparison["North"], width, label="North")
plt.bar(x, comparison["South"], width, label="South")
plt.bar(x + width, comparison["East"], width, label="East")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.title("Revenue Comparison: North vs South vs East")
plt.xticks(x, comparison.index)
plt.legend()
plt.show()



