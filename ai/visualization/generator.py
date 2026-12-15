import json
from io import StringIO

from utils.logger import logger

from ai.models.chart_response import ChartResponse
from ai.exceptions import VisualizationException
from ai.models.visualization_response import VisualizationResponse

from ai.visualization.metadata import generate_chart_metadata
from ai.visualization.chart_factory import (
    create_bar_chart,
    create_line_chart,
    create_pie_chart,
    create_scatter_chart
)

from ai.visualization.utils import identify_chart_columns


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

        try:
            title = generate_chart_metadata(question).title
        except VisualizationException:
            title = f"{y_column} by {x_column}"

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

        logger.info("Generating chart HTML...")

        buffer = StringIO()

        figure.write_html(

            buffer,

            include_plotlyjs="cdn",

            full_html=True

        )

        chart_html = buffer.getvalue()

        logger.info("Chart HTML generated successfully.")

        logger.info("========== Visualization Generation Finished ==========")

        return ChartResponse(

            generated=True,

            chart_type=visualization.chart_type,

            chart_title=title,

            chart_html=chart_html,
            figure=json.loads(figure.to_json())

        )

    except Exception as error:

        logger.exception(
            f"Visualization generation failed : {error}"
        )

        return ChartResponse(

            generated=False,

            error=str(error)

        )
