from dataclasses import dataclass
from typing import Optional


@dataclass
class ChartResponse:

    generated: bool

    chart_type: Optional[str] = None

    chart_title: Optional[str] = None

    chart_html: Optional[str] = None

    error: Optional[str] = None

    figure: Optional[dict] = None
