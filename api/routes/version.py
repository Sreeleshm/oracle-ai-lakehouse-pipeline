"""
Version API

Provides application version and build information.
"""

from datetime import datetime

from fastapi import APIRouter

from core.version import (
    APP_NAME,
    VERSION,
    API_VERSION,
    BUILD,
    ENVIRONMENT,
    AUTHOR,
    DESCRIPTION
)

router = APIRouter(

    prefix="/api/v1/version",

    tags=["Version"]

)


@router.get(
    "",
    summary="Application Version"
)
def version():

    return {

        "application": APP_NAME,

        "description": DESCRIPTION,

        "version": VERSION,

        "api_version": API_VERSION,

        "environment": ENVIRONMENT,

        "build": BUILD,

        "author": AUTHOR,

        "server_time": datetime.utcnow().isoformat(),

        "status": "UP"

    }
