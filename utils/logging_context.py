from contextvars import ContextVar

_request_context = ContextVar(
    "request_context",
    default=None
)


def set_request_context(context):

    _request_context.set(context)


def get_request_context():

    return _request_context.get()


def clear_request_context():

    _request_context.set(None)