from storage.object_storage import upload_file

parquet_file = download_report()

upload_file(
    parquet_file,
    "bronze",
    "fusion/Receivables_Report.parquet"
)
