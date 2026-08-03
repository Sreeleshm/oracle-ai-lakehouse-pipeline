from dataclasses import dataclass
from typing import Optional


@dataclass
class VisualizationResponse:

    show_chart: bool

    chart_type: Optional[str] = None
