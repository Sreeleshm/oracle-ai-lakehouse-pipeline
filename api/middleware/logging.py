import time
from uuid import uuid4
from datetime import datetime

from fastapi import FastAPI
from starlette.middleware.base import BaseHTTPMiddleware

from utils.logger import logger
from utils.logging_context import (
    set_request_context,
    clear_request_context
)
from utils.request_context import RequestContext

class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):

        request_id = f"REQ-{uuid4().hex[:8].upper()}"

        context = RequestContext(

            request_id=request_id,

            username=None,

            start_time=datetime.utcnow()

        )

        set_request_context(context)

        start = time.perf_counter()

        logger.info(
            "Incoming request: %s %s",
            request.method,
            request.url.path
        )

        try:

            response = await call_next(request)

        finally:

            elapsed = round(
                time.perf_counter() - start,
                3
            )

            logger.info(
                "Completed request in %.3f sec",
                elapsed
            )

            clear_request_context()

        return response


def register_logging(app: FastAPI):

    app.add_middleware(
        LoggingMiddleware
    )