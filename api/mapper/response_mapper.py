from typing import Any, Dict, List

from ai.models.ai_response import AIResponse

from api.models.chat_response import ChatResponse


class ResponseMapper:
    """
    Maps internal AIResponse objects into API responses.
    """

    @staticmethod
    def map(ai_response: AIResponse) -> ChatResponse:

        table_data: List[Dict[str, Any]] = []

        if ai_response.dataframe is not None:

            table_data = (
                ai_response.dataframe
                .to_dict(orient="records")
            )

        chart = None

        if ai_response.chart:

            chart = {
                "generated": ai_response.chart.generated,
                "chart_type": ai_response.chart.chart_type,
                "chart_title": ai_response.chart.chart_title,
                "chart_file": None,
                "chart_html": ai_response.chart.chart_html,
                "figure": ai_response.chart.figure,
                "error": ai_response.chart.error
            }

        return ChatResponse(

            conversation_id=ai_response.conversation_id,

            status=ai_response.status,

            answer=ai_response.answer,

            generated_sql=ai_response.generated_sql,

            validated_sql=ai_response.validated_sql,

            execution_time=ai_response.execution_time,

            row_count=ai_response.row_count,

            show_table=ai_response.show_table,

            table_data=table_data,

            chart=chart,

            error=ai_response.error

        )
