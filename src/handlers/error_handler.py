from logging import Logger
import time
from typing import TypedDict


class T_Error(TypedDict):
    error: str
    time_epoch_sec: int
    id: int

class ErrorHandler():

    def __init__(self):
        self.id_counter = 0
        self.errors: list[T_Error] = []

    def add_error_and_log(self, error: str, logger: Logger) -> None:
        self.errors.append({
            "error": error,
            "id": self.id_counter,
            "time_epoch_sec": int(time.time())
        })

        self.id_counter += 1

        logger.error(error)