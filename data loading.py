import pandas as pd

def load_data(file_path):
    df = pd.read_csv(file_path)
    return df

def explore_data(df):
    print(df.head())
    print(df.info())
    print(df.describe())
    print(df.isnull().sum())
