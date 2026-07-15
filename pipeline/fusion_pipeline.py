from extract.fusion_extract import download_report

from storage.object_storage import upload_file, object_exists

from utils.logger import logger

import os


def run_fusion_pipeline():

    logger.info("========== Fusion Pipeline Started ==========")

    try:

        parquet_file = download_report()

        object_name = f"fusion/{os.path.basename(parquet_file)}"

        if object_exists("bronze", object_name):

            logger.info(f"{object_name} already exists. Skipping upload.")

            print(f"Skipped : {object_name}")

        else:

            upload_file(
                parquet_file,
                "bronze",
                object_name
            )

            logger.info("Fusion report uploaded successfully.")

            print("Fusion report uploaded.")

    except Exception as e:

        logger.exception(f"Fusion pipeline failed: {e}")

    logger.info("========== Fusion Pipeline Finished ==========")
