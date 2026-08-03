class AIException(Exception):
    """
    Base exception for all AI module exceptions.
    """

    def __init__(self, message):

        super().__init__(message)

        self.message = message