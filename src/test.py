from transform import transform_data

clean_df, rejected_df = transform_data()

print("Clean records:", len(clean_df))
print("Rejected records:", len(rejected_df))

print(rejected_df[['OrderID', 'RejectionReason']])