from typing import Any, Dict, List, Optional

from pydantic import BaseModel


class ChatResponse(BaseModel):

    conversation_id: str

    status: str

    answer: str

    generated_sql: str

    validated_sql: str

    execution_time: float

    row_count: int

    show_table: bool

    table_data: Optional[List[Dict[str, Any]]] = None

    chart: Optional[Dict[str, Any]] = None

    error: Optional[str] = None

    conversation_title: Optional[str] = None
