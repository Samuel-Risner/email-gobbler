class AuthToken:

    def __init__(self, token: str, timestamp: int) -> None:
        self.token = token
        self.timestamp = timestamp