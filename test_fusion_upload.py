from extract.fusion_extract import download_report
from storage.object_storage import upload_file

print("Starting Fusion Extraction...")

parquet_file = download_report()

print(f"Generated Parquet: {parquet_file}")

print("Uploading to OCI Object Storage...")

upload_file(
    parquet_file,
    "bronze",
    f"fusion/{parquet_file.split('/')[-1]}"
)

print("Fusion upload completed successfully.")
