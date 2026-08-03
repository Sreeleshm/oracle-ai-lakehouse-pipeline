from utils.logger import logger

from ai.models.visualization_response import VisualizationResponse

def detect_visualization(question: str) -> VisualizationResponse:

    logger.info("========== Visualization Detection Started ==========")

    try:

        question = question.strip().lower()

        visualization_keywords = [

            "chart",
            "graph",
            "plot",
            "visualize",
            "visualization",
            "dashboard"

        ]

        if not any(keyword in question for keyword in visualization_keywords):

            logger.info("Visualization not requested.")

            logger.info("========== Visualization Detection Finished ==========")

            return VisualizationResponse(
                show_chart=False
            )

        if "bar chart" in question or "bar graph" in question:

            chart_type = "bar"

        elif "line chart" in question or "line graph" in question or "trend" in question:

            chart_type = "line"

        elif "pie chart" in question:

            chart_type = "pie"

        elif "scatter" in question:

            chart_type = "scatter"

        else:

            chart_type = "bar"

        logger.info("Visualization requested : True")
        logger.info(f"Chart Type             : {chart_type}")

        logger.info("========== Visualization Detection Finished ==========")

        return VisualizationResponse(

            show_chart=True,

            chart_type=chart_type

        )

    except Exception as error:

        logger.exception(f"Visualization detection failed : {error}")

        return VisualizationResponse(
            show_chart=False
        )
