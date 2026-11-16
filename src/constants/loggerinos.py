import logging

from constants.my_paths import SETUP_LOG_FILE, USER_HANDLER_LOG_FILE, USERS_LOG_FILE

log_format = logging.Formatter(
    fmt="{asctime} - {name} - {levelname} - {message}",
    style="{",
    datefmt="%Y-%m-%d %H:%M",
)

def get_logger(name: str, file: str) -> logging.Logger:
    logger = logging.getLogger(name)

    file_handler = logging.FileHandler(filename=file, encoding="utf-8", mode="a")
    file_handler.setFormatter(log_format)
    logger.addHandler(file_handler)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(log_format)
    logger.addHandler(console_handler)

    logger.setLevel(logging.DEBUG)

    return logger

SETUP_LOGGER = get_logger("Setup", SETUP_LOG_FILE)
USER_HANDLER_LOGGER = get_logger("User Handler", USER_HANDLER_LOG_FILE)
USER_LOGGER = get_logger("User", USERS_LOG_FILE)