from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class RequestContext:

    request_id: str
    username: Optional[str] = None
    start_time: Optional[datetime] = None