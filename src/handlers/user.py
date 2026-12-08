import json, os, shutil
from pathlib import Path
from typing import TypedDict

import bcrypt

from constants.loggerinos import USER_LOGGER
from constants.my_paths import USER_AUTH_TOKEN_FILENAME, USER_DATA_DIR
from handlers.auth_token import AuthToken

class T_auth_token(TypedDict):
    token: str
    timestamp: int

class User:

    def __init__(self, name_utf8: str, pswd_hash: str, id: int, admin: bool) -> None:
        self.name_utf8: str = name_utf8
        self.pswd_hash = pswd_hash
        self.id = id
        self.admin = admin

        self.DATA_FOLDER = os.path.join(USER_DATA_DIR, str(self.id))
        self.AUTH_TOKEN_FILE = os.path.join(self.DATA_FOLDER, USER_AUTH_TOKEN_FILENAME)

        self.__create_data_folder()

    def __create_data_folder(self) -> None:
        USER_LOGGER.debug(f"Checking if data folder for user {self.id} needs to be created...")

        if not Path(self.DATA_FOLDER).exists():
            USER_LOGGER.debug("Folder does not exist, creating it...")

            os.mkdir(self.DATA_FOLDER)

            USER_LOGGER.debug("Successfully created data folder!")

            return

        USER_LOGGER.debug("Folder already exists! (everything is already OK)")

    def load_auth_tokens(self) -> list[AuthToken]:
        USER_LOGGER.debug(f"Loading auth tokens for user {self.id}...")

        if not Path(self.AUTH_TOKEN_FILE).exists():
            USER_LOGGER.debug("Auth token file does not exist, creating it...")

            with open(self.AUTH_TOKEN_FILE, "w") as d:
                json.dump([], d)

            USER_LOGGER.debug("Created auth token file! (Finished loading auth tokens)")

            return []

        with open(self.AUTH_TOKEN_FILE, "r") as d:
            data: list[T_auth_token] = json.load(d)

        res: list[AuthToken] = []

        for t in data:
            res.append(AuthToken(
                t["token"],
                t["timestamp"]
            ))

        USER_LOGGER.debug("Finished loading auth tokens!")

        return res

    def save_auth_tokens(self, auth_tokens: list[AuthToken]) -> None:
        USER_LOGGER.debug(f"Saving auth tokens for user {self.id}")

        data: list[T_auth_token] = []

        for t in auth_tokens:
            data.append({
                "token": t.token,
                "timestamp": t.timestamp
            })

        with open(self.AUTH_TOKEN_FILE, "w") as d:
            json.dump(data, d)

        USER_LOGGER.debug("Finished saving auth tokens!")

    def edit(self, new_username: str | None, new_password: str | None, make_admin: bool) -> None:
        if new_username is not None: self.name_utf8 = new_username
        if new_password is not None: self.pswd_hash = bcrypt.hashpw(new_password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
        self.admin = make_admin

    def delete_files(self) -> None:
        shutil.rmtree(self.DATA_FOLDER)