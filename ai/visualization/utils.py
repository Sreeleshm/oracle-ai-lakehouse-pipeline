import re

import pandas as pd

from utils.logger import logger


def identify_chart_columns(dataframe):

    logger.info("Identifying chart columns.")

    categorical_columns = []

    numeric_columns = []

    for column in dataframe.columns:

        if pd.api.types.is_numeric_dtype(dataframe[column]):

            numeric_columns.append(column)

        else:

            categorical_columns.append(column)

    if not categorical_columns:

        logger.info("No categorical column found.")

        return None, None

    if not numeric_columns:

        logger.info("No numeric column found.")

        return None, None

    x_column = categorical_columns[0]

    y_column = numeric_columns[0]

    logger.info(f"Selected X Column : {x_column}")
    logger.info(f"Selected Y Column : {y_column}")

    return x_column, y_column