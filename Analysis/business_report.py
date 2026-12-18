
from Sales import df, pd

# Prepare data
df["Date"] = pd.to_datetime(df["Date"])

# =====================================
# 1. OVERALL BUSINESS PERFORMANCE
# =====================================

total_revenue = df["Revenue"].sum()

total_orders = df["Order_ID"].nunique()

total_products = df["Quantity"].sum()

average_order_value = (
    df.groupby("Order_ID")["Revenue"].sum().mean()
)

# =====================================
# 2. BEST PERFORMING CATEGORY
# =====================================

category_revenue = df.groupby("Category")["Revenue"].sum()

best_category = category_revenue.idxmax()
best_category_revenue = category_revenue.max()

# =====================================
# 3. BEST SELLING PRODUCT
# =====================================

product_revenue = df.groupby("Product")["Revenue"].sum()

best_product = product_revenue.idxmax()
best_product_revenue = product_revenue.max()

# =====================================
# 4. BEST PERFORMING CITY
# =====================================

city_revenue = df.groupby("City")["Revenue"].sum()

best_city = city_revenue.idxmax()
best_city_revenue = city_revenue.max()

# =====================================
# 5. POPULAR PAYMENT METHOD
# =====================================

payment_count = df["Payment_Method"].value_counts()

popular_payment = payment_count.idxmax()
payment_count_value = payment_count.max()

# =====================================
# 6. DAILY SALES PERFORMANCE
# =====================================

daily_revenue = df.groupby("Date")["Revenue"].sum()

best_sales_day = daily_revenue.idxmax()
best_day_revenue = daily_revenue.max()

worst_sales_day = daily_revenue.idxmin()
worst_day_revenue = daily_revenue.min()

# =====================================
# 7. PRINT BUSINESS REPORT
# =====================================

print("=" * 60)
print("           E-COMMERCE BUSINESS REPORT")
print("=" * 60)

print("\nOVERALL BUSINESS PERFORMANCE")

print("Total Revenue       : ₹", total_revenue)
print("Total Orders        :", total_orders)
print("Products Sold       :", total_products)
print("Average Order Value : ₹", round(average_order_value, 2))

print("\nBEST BUSINESS INSIGHTS")

print("Best Category       :", best_category)
print("Category Revenue    : ₹", best_category_revenue)

print("Best Product        :", best_product)
print("Product Revenue     : ₹", best_product_revenue)

print("Best City           :", best_city)
print("City Revenue        : ₹", best_city_revenue)

print("Popular Payment     :", popular_payment)
print("Payment Count       :", payment_count_value)

print("\nDAILY SALES PERFORMANCE")

print("Best Sales Day      :", best_sales_day.date())
print("Highest Revenue     : ₹", best_day_revenue)

print("Worst Sales Day     :", worst_sales_day.date())
print("Lowest Revenue      : ₹", worst_day_revenue)

print("=" * 60)
print("             REPORT GENERATED")
print("=" * 60)
