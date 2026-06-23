def category_sales(df):
    return df.groupby('Category')['Sales'].sum()

def top_products(df):
    return df.groupby('Product')['Sales'].sum().sort_values(ascending=False)

def average_order_value(df):
    return df['Sales'].mean()

def peak_sales_period(df):
    daily_sales = df.groupby('Date')['Sales'].sum()
    return daily_sales.idxmax()
