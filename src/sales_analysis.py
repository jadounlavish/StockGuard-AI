
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load dataset
BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "data" / "processed" / "sales_clean.csv"

df = pd.read_csv(FILE_PATH)
df["date"] = pd.to_datetime(df["date"])

# 1. Store-wise sales analysis
store_sales = df.groupby("store")["sales"].sum().sort_values(ascending=False)

print("\n===== STORE PERFORMANCE ANALYSIS =====")
print(store_sales)
print("\nHighest Selling Store:", store_sales.idxmax())
print("Total Sales:", store_sales.max())
print("\nLowest Selling Store:", store_sales.idxmin())
print("Total Sales:", store_sales.min())

# 2. Product-wise sales analysis
product_sales = df.groupby("item")["sales"].sum().sort_values(ascending=False)

print("\n===== TOP 10 BEST SELLING PRODUCTS =====")
print(product_sales.head(10))

print("\n===== TOP 10 LOWEST SELLING PRODUCTS =====")
print(product_sales.tail(10))

# 3. Monthly sales analysis
monthly_sales = df.groupby(df["date"].dt.to_period("M"))["sales"].sum()

print("\n===== MONTHLY SALES TREND =====")
print(monthly_sales)
print("\nHighest Sales Month:", monthly_sales.idxmax())
print("Sales:", monthly_sales.max())
print("\nLowest Sales Month:", monthly_sales.idxmin())
print("Sales:", monthly_sales.min())

# 4. Store and Product demand analysis
store_product_sales = (
    df.groupby(["store", "item"])["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== TOP 10 STORE-PRODUCT COMBINATIONS =====")
print(store_product_sales.head(10))

# 5. Monthly sales graph
monthly_sales.plot(figsize=(12, 5), marker="o")
plt.title("Monthly Sales Trend (2013-2017)")
plt.xlabel("Month")
plt.ylabel("Total Units Sold")
plt.grid(True)
plt.tight_layout()
plt.savefig(BASE_DIR / "reports" / "monthly_sales_trend.png")
plt.show()
plt.close()

# 6. Store sales graph
store_sales.plot(kind="bar", figsize=(10, 5))
plt.title("Store-wise Sales Performance")
plt.xlabel("Store ID")
plt.ylabel("Total Units Sold")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()
plt.savefig(BASE_DIR / "reports" / "store_sales.png")
plt.show()
plt.close()

# 7. Top products graph
top_products = product_sales.head(10).sort_values()
top_products.plot(kind="barh", figsize=(10, 6))
plt.title("Top 10 Best Selling Products")
plt.xlabel("Total Units Sold")
plt.ylabel("Product ID")
plt.tight_layout()
plt.savefig(BASE_DIR / "reports" / "top_products.png")
plt.show()
plt.close()

print("\n===== ALL SALES ANALYSIS COMPLETED =====")
