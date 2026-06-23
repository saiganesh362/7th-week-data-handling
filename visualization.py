import matplotlib.pyplot as plt

def sales_trend(df):

    trend = df.groupby('Date')['Sales'].sum()

    trend.plot()

    plt.title("Sales Trend")

    plt.savefig(
        "visualizations/sales_trend.png"
    )

    plt.close()

def category_pie(category_sales):

    category_sales.plot(
        kind='pie',
        autopct='%1.1f%%'
    )

    plt.savefig(
        "visualizations/category_pie_chart.png"
    )

    plt.close()

def monthly_bar(monthly_sales):

    monthly_sales.plot(kind='bar')

    plt.savefig(
        "visualizations/monthly_sales.png"
    )

    plt.close()

def regional_sales(df):

    region = df.groupby('Region')['Sales'].sum()

    region.plot(kind='bar')

    plt.savefig(
        "visualizations/regional_sales.png"
    )

    plt.close()
