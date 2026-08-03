from pathlib import Path

from utils.logger import logger

from ai.models.chart_response import ChartResponse
from ai.models.visualization_response import VisualizationResponse

from ai.visualization.metadata import generate_chart_metadata
from ai.visualization.chart_factory import (
    create_bar_chart,
    create_line_chart,
    create_pie_chart,
    create_scatter_chart
)

from ai.ai_config.visualization_config import CHART_DIRECTORY

from ai.visualization.utils import (
    identify_chart_columns
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

CHART_DIRECTORY = PROJECT_ROOT / CHART_DIRECTORY


def generate_visualization(
    question: str,
    dataframe,
    visualization: VisualizationResponse
) -> ChartResponse:

    logger.info("========== Visualization Generation Started ==========")

    try:

        if visualization is None:

            logger.info("Visualization response is None.")

            return ChartResponse(
                generated=False,
                error="Visualization response is None."
            )

        if not visualization.show_chart:

            logger.info("Visualization not requested.")

            return ChartResponse(
                generated=False,
                error="Visualization not requested."
            )

        if dataframe is None or dataframe.empty:

            logger.info("DataFrame is empty.")

            return ChartResponse(
                generated=False,
                error="No data available for visualization."
            )

        x_column, y_column = identify_chart_columns(dataframe)

        if x_column is None or y_column is None:

            logger.info("Unable to identify chart columns.")

            return ChartResponse(
                generated=False,
                error="Unable to identify suitable chart columns."
            )

        metadata = generate_chart_metadata(question)

        title = metadata.title

        file_name = metadata.file_name + ".html"

        CHART_DIRECTORY.mkdir(
            parents=True,
            exist_ok=True
        )

        chart_path = CHART_DIRECTORY / file_name

        logger.info(f"Chart Type : {visualization.chart_type}")
        logger.info(f"X Column   : {x_column}")
        logger.info(f"Y Column   : {y_column}")

        chart_creators = {

            "bar": create_bar_chart,

            "line": create_line_chart,

            "pie": create_pie_chart,

            "scatter": create_scatter_chart

        }

        creator = chart_creators.get(
            visualization.chart_type
        )

        if creator is None:

            logger.info("Unsupported chart type.")

            return ChartResponse(

                generated=False,

                error=f"Unsupported chart type : {visualization.chart_type}"

            )

        figure = creator(

            dataframe,

            x_column,

            y_column,

            title

        )

        figure.write_html(

            str(chart_path),

            include_plotlyjs="cdn",

            full_html=True

        )

        logger.info(f"Chart saved : {chart_path}")

        logger.info("========== Visualization Generation Finished ==========")

        return ChartResponse(

            generated=True,

            chart_type=visualization.chart_type,

            chart_title=title,

            chart_file=str(chart_path)

        )

    except Exception as error:

        logger.exception(
            f"Visualization generation failed : {error}"
        )

        return ChartResponse(

            generated=False,

            error=str(error)
        )
