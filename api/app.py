from fastapi import FastAPI

from api.routes.chat import router as chat_router
from api.routes.health import router as health_router
from api.routes.version import router as version_router

from api.middleware import (
    register_cors,
    register_logging
)

from api.exception_handlers import (
    register_exception_handlers
)

app = FastAPI(
    title="Oracle AI Data Assistant",
    description="REST API for the Oracle AI Data Assistant.",
    version="1.0.0"
)

register_logging(app)
register_cors(app)
register_exception_handlers(app)

app.include_router(chat_router)
app.include_router(health_router)
app.include_router(version_router)