from fastapi import APIRouter

router = APIRouter(
    prefix="/version",
    tags=["Version"]
)


@router.get("")
def version():

    return {

        "application": "Oracle AI DB Assistant",

        "version": "1.0.0"

    }