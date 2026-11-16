import os
from pathlib import Path

from constants.loggerinos import USER_LOGGER
from constants.my_paths import USER_DATA_DIR

class User:

    def __init__(self, name_utf8: str, pswd_hash: str, id: int, admin: bool) -> None:
        self.name_utf8 = name_utf8
        self.pswd_hash = pswd_hash
        self.id = id
        self.admin = admin

        self.DATA_FOLDER = os.path.join(USER_DATA_DIR, str(self.id))

        self.__create_data_folder()

    def __create_data_folder(self) -> None:
        USER_LOGGER.debug(f"Checking if data folder for user {self.id} needs to be created...")

        if not Path(self.DATA_FOLDER).exists():
            USER_LOGGER.debug("Folder does not exist, creating it...")

            os.mkdir(self.DATA_FOLDER)

            USER_LOGGER.debug("Successfully created data folder!")

            return

        USER_LOGGER.debug("Folder already exists! (everything is already OK)")
