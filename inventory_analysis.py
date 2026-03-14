import pandas as pd
import sqlite3

print("Starting inventory analysis...")

data = pd.read_excel("inventory_data.xlsx")

print("Excel data loaded:")
print(data)


conn = sqlite3.connect("inventory.db")


data.to_sql("inventory", conn, if_exists="replace", index=False)

print("Data stored in SQL database")


low_stock = pd.read_sql_query("""
SELECT Product_Name, Stock, Reorder_Level
FROM inventory
WHERE Stock < Reorder_Level
""", conn)

print("Low stock products:")
print(low_stock)


inventory_value = pd.read_sql_query("""
SELECT Product_Name, Stock, Unit_Price,
(Stock * Unit_Price) AS Inventory_Value
FROM inventory
""", conn)

print("Inventory value:")
print(inventory_value)


stockout = pd.read_sql_query("""
SELECT Product_Name, Stock, Monthly_Demand,
(Stock * 1.0 / Monthly_Demand) AS Months_Remaining
FROM inventory
""", conn)

print("Stockout prediction:")
print(stockout)


with pd.ExcelWriter("inventory_analysis_report.xlsx") as writer:
    low_stock.to_excel(writer, sheet_name="Low Stock", index=False)
    inventory_value.to_excel(writer, sheet_name="Inventory Value", index=False)
    stockout.to_excel(writer, sheet_name="Stockout Forecast", index=False)

print("Full inventory report generated!")

conn.close()