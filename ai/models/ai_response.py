from dataclasses import dataclass
from typing import Optional, List

import pandas as pd

from ai.models.chart_response import ChartResponse

@dataclass
class AIResponse:

    question: str

    generated_sql: str

    validated_sql: str

    dataframe: Optional[pd.DataFrame]

    answer: str

    row_count: int

    status: str

    show_table: bool

    execution_time: Optional[float]

    chart: Optional[ChartResponse] = None

    error: Optional[str] = None

    conversation_log: Optional[List[str]] = None

    conversation_id: Optional[str] = None
