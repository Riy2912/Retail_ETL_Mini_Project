import pandas as pd

def transform_data():

    df = pd.read_csv("data/raw/sales.csv")

    df['OrderDate'] = pd.to_datetime(df['OrderDate'])

    # Remove exact duplicates
    df = df.drop_duplicates()

    # Separate rejected records
    rejected_df = df[df['UnitPrice'].isnull()].copy() #missing price

    # Clean valid records
    df = df.dropna(subset=['Product']) # missing products
    df = df[df['Quantity'] > 0] #-ve quantity
    df = df.dropna(subset=['UnitPrice']) #missing price

    # Calculate sales amount
    df['SalesAmount'] = df['Quantity'] * df['UnitPrice']

    return df, rejected_df