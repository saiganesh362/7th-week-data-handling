import pandas as pd

def clean_data(df):
    df.drop_duplicates(inplace=True)

    df['Date'] = pd.to_datetime(df['Date'])

    df['Sales'] = df['Quantity'] * df['Price']

    return df
