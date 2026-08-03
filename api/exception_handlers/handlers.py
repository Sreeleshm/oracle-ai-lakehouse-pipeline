from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse

from ai.exceptions import (
    AIException,
    DatabaseException,
    SQLException,
    ValidationException,
    LLMException
)

from api.models import ErrorResponse

from utils.logging_context import get_request_context

def register_exception_handlers(app: FastAPI):

    @app.exception_handler(DatabaseException)
    async def database_exception_handler(
        request: Request,
        exc: DatabaseException
    ):

        context = get_request_context()

        return JSONResponse(

            status_code=500,

            content=ErrorResponse(

                error_code="DATABASE_ERROR",

                message=str(exc),

                request_id=context.request_id if context else None

            ).model_dump()

        )

    @app.exception_handler(SQLException)
    async def sql_exception_handler(
        request: Request,
        exc: SQLException
    ):

        context = get_request_context()

        return JSONResponse(

            status_code=400,

            content=ErrorResponse(

                error_code="SQL_ERROR",

                message=str(exc),

                request_id=context.request_id if context else None

            ).model_dump()

        )

    @app.exception_handler(ValidationException)
    async def validation_exception_handler(
        request: Request,
        exc: ValidationException
    ):

        context = get_request_context()

        return JSONResponse(

            status_code=400,

            content=ErrorResponse(

                error_code="VALIDATION_ERROR",

                message=str(exc),

                request_id=context.request_id if context else None

            ).model_dump()

        )

    @app.exception_handler(LLMException)
    async def llm_exception_handler(
        request: Request,
        exc: LLMException
    ):

        context = get_request_context()

        return JSONResponse(

            status_code=500,

            content=ErrorResponse(

                error_code="LLM_ERROR",

                message=str(exc),

                request_id=context.request_id if context else None

            ).model_dump()

        )

    @app.exception_handler(AIException)
    async def ai_exception_handler(
        request: Request,
        exc: AIException
    ):

        context = get_request_context()

        return JSONResponse(

            status_code=500,

            content=ErrorResponse(

                error_code="AI_ERROR",

                message=str(exc),

                request_id=context.request_id if context else None

            ).model_dump()

        )

    @app.exception_handler(Exception)
    async def generic_exception_handler(
        request: Request,
        exc: Exception
    ):

        context = get_request_context()

        return JSONResponse(

            status_code=500,

            content=ErrorResponse(

                error_code="INTERNAL_SERVER_ERROR",

                message="An unexpected error occurred.",

                request_id=context.request_id if context else None

            ).model_dump()

        )