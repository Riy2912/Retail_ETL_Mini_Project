
from transform import transform_data
from db_connection import engine
from audit import log_pipeline_run
from sqlalchemy import text

source_count = 0
loaded_count = 0
rejected_count = 0
inserted_count = 0
updated_count = 0

try:
    # 1. Extract and transform
    clean_df, rejected_df = transform_data()

    source_count = len(clean_df) + len(rejected_df)
    loaded_count = len(clean_df)
    rejected_count = len(rejected_df)

    # 2. Load staging and update target
    with engine.begin() as connection:

        connection.execute(text("TRUNCATE TABLE stg.Orders"))

        clean_df.to_sql(
            name="Orders",
            con=connection,
            schema="stg",
            if_exists="append",
            index=False
        )

        connection.execute(text("TRUNCATE TABLE stg.RejectedSales"))

        rejected_df.to_sql(
            name="RejectedSales",
            con=connection,
            schema="stg",
            if_exists="append",
            index=False
        )

        # 3. Update existing records
        update_result = connection.execute(text("""
            UPDATE t
            SET
                t.OrderDate = s.OrderDate,
                t.CustomerID = s.CustomerID,
                t.Product = s.Product,
                t.Quantity = s.Quantity,
                t.UnitPrice = s.UnitPrice,
                t.SalesAmount = s.SalesAmount
            FROM dbo.Orders t
            INNER JOIN stg.Orders s
                ON t.OrderID = s.OrderID
            WHERE
                ISNULL(t.OrderDate, '19000101') <> ISNULL(s.OrderDate, '19000101')
                OR ISNULL(t.CustomerID, '') <> ISNULL(s.CustomerID, '')
                OR ISNULL(t.Product, '') <> ISNULL(s.Product, '')
                OR ISNULL(t.Quantity, -1) <> ISNULL(s.Quantity, -1)
                OR ISNULL(t.UnitPrice, -1) <> ISNULL(s.UnitPrice, -1)
                OR ISNULL(t.SalesAmount, -1) <> ISNULL(s.SalesAmount, -1);
        """))

        updated_count = max(update_result.rowcount, 0)

        # 4. Insert new records
        insert_result = connection.execute(text("""
            INSERT INTO dbo.Orders
            (
                OrderID, OrderDate, CustomerID,
                Product, Quantity, UnitPrice, SalesAmount
            )
            SELECT
                s.OrderID, s.OrderDate, s.CustomerID,
                s.Product, s.Quantity, s.UnitPrice, s.SalesAmount
            FROM stg.Orders s
            WHERE NOT EXISTS (
                SELECT 1
                FROM dbo.Orders t
                WHERE t.OrderID = s.OrderID
            );
        """))

        inserted_count = max(insert_result.rowcount, 0)

    # 5. Log successful execution
    log_pipeline_run(
        source=source_count,
        loaded=loaded_count,
        rejected=rejected_count,
        status="SUCCESS",
        inserted=inserted_count,
        updated=updated_count
    )

    print("ETL pipeline completed successfully!")
    print("Inserted records:", inserted_count)
    print("Updated records:", updated_count)

except Exception as e:

    print("ETL Pipeline failed:", e)

    try:
        log_pipeline_run(
            source=source_count,
            loaded=loaded_count,
            rejected=rejected_count,
            status="FAILED",
            inserted=inserted_count,
            updated=updated_count,
            error_message=str(e)[:2000]
        )
    except Exception as audit_error:
        print("Audit logging also failed:", audit_error)

    raise
