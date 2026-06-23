def monthly_growth(df):

    df['Month'] = df['Date'].dt.to_period('M')

    monthly_sales = df.groupby('Month')['Sales'].sum()

    growth = monthly_sales.pct_change()*100

    return growth

def customer_pattern(df):
    return df.groupby('CustomerID')['Sales'].sum()

def customer_lifetime_value(df):
    return df.groupby('CustomerID')['Sales'].sum()

def sales_forecast(df):

    monthly_sales = df.groupby(
        df['Date'].dt.to_period('M')
    )['Sales'].sum()

    forecast = monthly_sales.rolling(window=2).mean()

    return forecast
