from src.data_loading import *
from src.data_cleaning import *
from src.basic_analysis import *
from src.advanced_analysis import *
from src.visualization import *
from src.reporting import *

df = load_data("data/sales_data.csv")

explore_data(df)

df = clean_data(df)

cat_sales = category_sales(df)

print(cat_sales)

print(top_products(df))

print(
    average_order_value(df)
)

print(
    peak_sales_period(df)
)

print(
    monthly_growth(df)
)

print(
    customer_pattern(df)
)

print(
    customer_lifetime_value(df)
)

print(
    sales_forecast(df)
)

sales_trend(df)

category_pie(cat_sales)

regional_sales(df)

generate_summary(df)

df.to_excel(
    "reports/cleaned_sales_data.xlsx",
    index=False
)
