from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
import pandas as pd

app = FastAPI(
    title="Ecommerce Sales Analyzer",
    description="API for analyzing ecommerce sales data",
    version="1.0.0"
)

# Load CSV data
df = pd.read_csv("Data/ecommerce_sales.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]


@app.get("/")
def home():
    return {
        "message": "Welcome to Ecommerce Sales Analyzer API",
        "status": "Running"
    }


@app.get("/sales/summary")
def sales_summary():

    total_revenue = df["Revenue"].sum()

    total_orders = df["Order_ID"].nunique()

    total_units = df["Quantity"].sum()

    average_order_value = (
        df.groupby("Order_ID")["Revenue"].sum().mean()
    )

    product_revenue = df.groupby("Product")["Revenue"].sum()

    best_product = product_revenue.idxmax()

    category_revenue = df.groupby("Category")["Revenue"].sum()

    best_category = category_revenue.idxmax()

    return {
    "total_revenue": float(total_revenue),
    "total_orders": int(total_orders),
    "total_units_sold": int(total_units),
    "average_order_value": float(round(average_order_value, 2)),
    "best_product": str(best_product),
    "best_category": str(best_category)
}
@app.get("/sales/category")
def sales_category():
    Category_revenue =  df.groupby("Category")["Revenue"].sum()
    best_category = Category_revenue.idxmax()
    return {
        "category_revenue": {
            str(category): float(revenue)
            for category, revenue in Category_revenue.items()
        },
        "best_category": str(best_category),
        "highest_revenue": float(Category_revenue.max())
    }
@app.get("/sales/products")
def top_prod():
    top_prod = df.groupby("Product")["Revenue"].sum()
    best_prod =top_prod.idxmax()
    return {
        "Product Revenue": {
            str(product) : float(revenue)
            for product, revenue in top_prod.items()
        },
        "best product": str(best_prod),
        "highest revenue": float(top_prod.max())
    }

@app.get("/sales/monthly")
def monthly_sales():

    df["Date"] = pd.to_datetime(df["Date"])

    df["Month"] = df["Date"].dt.to_period("M")

    monthly_revenue = df.groupby("Month")["Revenue"].sum()

    return {
        "monthly_revenue": {
            str(month): float(revenue)
            for month, revenue in monthly_revenue.items()
        },
        "best_month": str(monthly_revenue.idxmax()),
        "highest_monthly_revenue": float(monthly_revenue.max())
    }
@app.get("/sales/region")
def sales_region():
   city_revenue = df.groupby("City")["Revenue"].sum()
   best_city = city_revenue.idxmax()
   
   return {
       "City Revenue": {
           str(city) : float(revenue)
           for city , revenue in city_revenue.items()
       },
       "Best City": str(best_city),
       "Revenue in best city":float(city_revenue.max())
   }
@app.get("/sales/payments")
def sales_payments():
    payment_count = df["Payment_Method"].value_counts()

    payment_revenue = df.groupby(["Payment_Method","City","Product"])["Revenue"].sum()
    return {
        "payment_count": {
            str(method): int(count)
            for method, count in payment_count.items()
        },
        "payment_revenue": {
            str(method): float(revenue)
            for method, revenue in payment_revenue.items()
        },
        "most_used_payment": str(payment_count.idxmax()),
        "highest_revenue_payment": str(payment_revenue.idxmax()),
        "highest_payment_revenue": float(payment_revenue.max()),
        
    }

@app.get("/sales/daily")
def daily_sales():

    df["Date"] = pd.to_datetime(df["Date"])

    daily_revenue = df.groupby("Date")["Revenue"].sum()

    return {
        "daily_revenue": {
            str(date.date()): float(revenue)
            for date, revenue in daily_revenue.items()
        },
        "best_sales_day": str(daily_revenue.idxmax().date()),
        "highest_daily_revenue": float(daily_revenue.max()),
        "lowest_sales_day": str(daily_revenue.idxmin().date()),
        "lowest_daily_revenue": float(daily_revenue.min())
    }
app.mount(
    "/dashboard",
    StaticFiles(directory="Frontend", html=True),
    name="dashboard"
)
