import sys

from pipeline.snowflake_pipeline import run_snowflake_pipeline
from pipeline.fusion_pipeline import run_fusion_pipeline

from utils.logger import logger


def main():

    logger.info("========== ETL Pipeline Started ==========")

    if len(sys.argv) != 2:

        print("\nUsage:")

        print("python3 main.py snowflake")

        print("python3 main.py fusion")

        print("python3 main.py all")

        return

    source = sys.argv[1].lower()

    if source == "snowflake":

        run_snowflake_pipeline()

    elif source == "fusion":

        run_fusion_pipeline()

    elif source == "all":

        run_snowflake_pipeline()

        run_fusion_pipeline()

    else:

        print("Invalid option")

        print("Choose: snowflake | fusion | all")

    logger.info("========== ETL Pipeline Finished ==========")


if __name__ == "__main__":

    main()
