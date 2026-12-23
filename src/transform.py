
import pandas as pd

def transform_data():

    df = pd.read_csv("data/raw/sales.csv")

    df['OrderDate'] = pd.to_datetime(df['OrderDate'])

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Identify conflicting duplicate OrderIDs
    duplicate_ids = df[
        df.duplicated(subset=['OrderID'], keep=False)
    ]['OrderID'].unique()

    conflicting_df = df[df['OrderID'].isin(duplicate_ids)].copy()
    conflicting_df['RejectionReason'] = 'Conflicting duplicate OrderID'

    # Remove conflicting IDs from clean candidates
    df = df[~df['OrderID'].isin(duplicate_ids)].copy()

    # 3. Identify records with missing required values
    missing_product = df[df['Product'].isna()].copy()
    missing_product['RejectionReason'] = 'Missing Product'

    missing_price = df[df['UnitPrice'].isna()].copy()
    missing_price['RejectionReason'] = 'Missing UnitPrice'

    # 4. Identify records with invalid quantity
    invalid_quantity = df[df['Quantity'] <= 0].copy()
    invalid_quantity['RejectionReason'] = 'Invalid Quantity'

    # 5. Combine rejected records
    rejected_df = pd.concat(
        [conflicting_df, missing_product, missing_price, invalid_quantity],
        ignore_index=True
    )

    # 6. Keep only valid records
    df = df.dropna(subset=['Product', 'UnitPrice'])
    df = df[df['Quantity'] > 0].copy()

    # 7. Calculate SalesAmount
    df['SalesAmount'] = df['Quantity'] * df['UnitPrice']

    return df, rejected_df
