import json

from utils.logger import logger

from ai.visualization.visualization_prompt import (
    build_visualization_prompt
)

from ai.llm.llm_client import ask_llm

from ai.models.chart_metadata import ChartMetadata

from ai.exceptions import (
    VisualizationException
)


def generate_chart_metadata(question):

    logger.info("========== Chart Metadata Started ==========")

    try:

        prompt = build_visualization_prompt(question)

        logger.info("Requesting chart metadata from Gemini...")

        response = ask_llm(prompt)

        logger.info(f"Gemini Response:\n{response}")

        metadata = json.loads(response)

        chart_metadata = ChartMetadata(

            title=metadata["title"],

            file_name=metadata["file_name"],

            description=metadata.get(
                "description",
                ""
            )

        )

        logger.info("Chart metadata generated successfully.")

        logger.info("========== Chart Metadata Finished ==========")

        return chart_metadata

    except Exception as error:

        logger.exception(
            f"Chart metadata generation failed : {error}"
        )

        raise VisualizationException(
            "Chart metadata generation failed."
        ) from error
