import logging

from utils.logging_context import (
    get_request_context
)


class RequestFormatter(logging.Formatter):

    def format(self, record):

        context = get_request_context()

        if context:

            record.request_id = context.request_id

            record.username = context.username

        else:

            record.request_id = "-"

            record.username = "-"

        return super().format(record)