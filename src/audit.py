
from db_connection import engine
from sqlalchemy import text

def log_pipeline_run(
    source,
    loaded,
    rejected,
    status,
    inserted=0,
    updated=0,
    error_message=None
):

    query = text("""
        INSERT INTO dbo.ETL_Audit_Log
        (
            PipelineName,
            SourceRecords,
            LoadedRecords,
            RejectedRecords,
            PipelineStatus,
            InsertedRecords,
            UpdatedRecords,
            ErrorMessage
        )
        VALUES
        (
            :pipeline,
            :source,
            :loaded,
            :rejected,
            :status,
            :inserted,
            :updated,
            :error
        )
    """)

    with engine.begin() as connection:
        connection.execute(query, {
            "pipeline": "RetailSalesETL",
            "source": source,
            "loaded": loaded,
            "rejected": rejected,
            "status": status,
            "inserted": inserted,
            "updated": updated,
            "error": error_message
        })
