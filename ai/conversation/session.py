from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

import pandas as pd

from ai.conversation.message import ConversationMessage
from ai.models.chart_response import ChartResponse
from ai.models.visualization_response import VisualizationResponse

@dataclass
class ConversationSession:

    conversation_id: str

    created_at: datetime

    updated_at: datetime

    history: List[ConversationMessage] = field(default_factory=list)

    last_question: Optional[str] = None

    last_sql: Optional[str] = None

    last_dataframe: Optional[pd.DataFrame] = None

    last_chart: Optional[ChartResponse] = None

    last_visualization: Optional[VisualizationResponse] = None

    def add_user_message(self, question):

        self.history.append(
            ConversationMessage(
                role="user",
                content=question,
                timestamp=datetime.now()
            )
        )

        self.updated_at = datetime.now()

    def add_assistant_message(self, answer):

        self.history.append(
            ConversationMessage(
                role="assistant",
                content=answer,
                timestamp=datetime.now()
            )
        )

        self.updated_at = datetime.now()

    def update_state(
        self,
        question,
        sql,
        dataframe,
        visualization,
        chart
    ):
        self.last_question = question
        self.last_sql = sql
        self.last_dataframe = dataframe
        self.last_visualization = visualization
        self.last_chart = chart
        self.updated_at = datetime.now()