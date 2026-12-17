import json, os, shutil
from pathlib import Path
from typing import TypedDict

import bcrypt

from constants.loggerinos import USER_LOGGER
from constants.my_paths import USER_ADMIN_STATE_FILENAME, USER_AUTH_TOKEN_FILENAME, USER_DATA_DIR, USER_PASSWORD_FILENAME, USER_USERNAME_FILENAME
from handlers.auth_token import AuthToken
from handlers.error_handler import ErrorHandler
from helpers.b64 import b64_to_str, str_to_base64


class T_auth_token(TypedDict):
    token: str
    timestamp: int

class T_initial_data(TypedDict):
    username_utf8: str
    password_hashed: str
    admin: bool

class T_admin_file(TypedDict):
    admin: bool


class User:

    def __init__(self, id: int, initial_data: None | T_initial_data, error_handler: ErrorHandler):
        """ Pass `None` to `initial_data` if the user data already exist and it will be loaded.
        If loading fails a `FileNotFoundError` is raised and the object should not be used anymore."""

        self.id = id

        self.DATA_FOLDER = os.path.join(USER_DATA_DIR, str(self.id))
        self.AUTH_TOKEN_FILE = os.path.join(self.DATA_FOLDER, USER_AUTH_TOKEN_FILENAME)
        self.USERNAME_FILE = os.path.join(self.DATA_FOLDER, USER_USERNAME_FILENAME)
        self.PASSWORD_FILE = os.path.join(self.DATA_FOLDER, USER_PASSWORD_FILENAME)
        self.ADMIN_STATE = os.path.join(self.DATA_FOLDER, USER_ADMIN_STATE_FILENAME)

        self.__create_data_folder()

        self.username_utf8 = ""
        self.password_hashed = ""
        self.admin = False

        if initial_data is not None:
            self.username_utf8 = initial_data["username_utf8"]
            self.password_hashed = initial_data["password_hashed"]
            self.admin = initial_data["admin"]

            self.__save_username_b64(str_to_base64(self.username_utf8))
            self.__save_password_hashed(self.password_hashed)
            self.__save_admin_state(self.admin)

            return

        u_b64 = self.__load_username_b64(error_handler)
        p_h = self.__load_password_hashed(error_handler)
        a = self.__load_admin_state(error_handler)

        if u_b64 is None or p_h is None or a is None:
            raise FileNotFoundError()

        self.username_utf8 = b64_to_str(u_b64)
        self.password_hashed = p_h
        self.admin = a

    def __create_data_folder(self) -> None:
        """If it does not exist yet, the data folder for the user is created."""

        USER_LOGGER.debug(f"Checking if data folder for user {self.id} needs to be created...")

        if not Path(self.DATA_FOLDER).exists():
            USER_LOGGER.debug("Folder does not exist, creating it...")

            os.mkdir(self.DATA_FOLDER)

            USER_LOGGER.debug("Successfully created data folder!")

            return

        USER_LOGGER.debug("Folder already exists! (everything is already OK)")

    def load_auth_tokens(self) -> list[AuthToken]:
        """Gets the users auth tokens from their file and returns them.
        If the file does not exist it is created and an empty list is returned."""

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
        """Saves the passed auth tokens to their file."""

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

    def __load_password_hashed(self, error_handler: ErrorHandler) -> str | None:
        """Loads the users password from its file and returns it.
        If the file does not exit `None` is returned and an error is reported to the passed `error_handler`."""

        USER_LOGGER.debug(f"Loading password for user {self.id}...")
        
        if not Path(self.PASSWORD_FILE).exists():
            error_handler.add_error_and_log(f"Password file for user {self.id} does not exist!", USER_LOGGER)
            return None

        with open(self.PASSWORD_FILE, "r") as d:
            password = d.read()

        USER_LOGGER.debug("Finished loading password!")

        return password

    def __save_password_hashed(self, password_hashed: str) -> None:
        """Writes the passed password to its file."""

        USER_LOGGER.debug(f"Saving password for user {self.id}...")

        with open(self.PASSWORD_FILE, "w") as d:
            d.write(password_hashed)

        USER_LOGGER.debug("Finished saving password!")

    def __load_username_b64(self, error_handler: ErrorHandler) -> str | None:
        """Loads the users username from its file and returns it.
        If the file does not exit `None` is returned and an error is reported to the passed `error_handler`."""

        USER_LOGGER.debug(f"Loading username for user {self.id}...")
        
        if not Path(self.USERNAME_FILE).exists():
            error_handler.add_error_and_log(f"Username file for user {self.id} does not exist!", USER_LOGGER)
            return None

        with open(self.USERNAME_FILE, "r") as d:
            username = d.read()

        USER_LOGGER.debug("Finished loading username!")

        return username

    def __save_username_b64(self, username_b64: str) -> None:
        """Writes the passed username to its file."""
        
        USER_LOGGER.debug(f"Saving username for user {self.id}...")

        with open(self.USERNAME_FILE, "w") as d:
            d.write(username_b64)

        USER_LOGGER.debug("Finished saving username!")

    def __load_admin_state(self, error_handler: ErrorHandler) -> bool | None:
        """Loads the users admin state from its file and returns it.
        If the file does not exit `None` is returned and an error is reported to the passed `error_handler`."""

        USER_LOGGER.debug(f"Loading admin state for user {self.id}...")
        
        if not Path(self.ADMIN_STATE).exists():
            error_handler.add_error_and_log(f"Admin state file for user {self.id} does not exist!", USER_LOGGER)
            return None

        with open(self.ADMIN_STATE, "r") as d:
            data: T_admin_file = json.load(d)

        USER_LOGGER.debug("Finished loading admin state!")

        return data["admin"]

    def __save_admin_state(self, is_admin: bool) -> None:
        """Writes the users admin state to its file."""
        
        USER_LOGGER.debug(f"Saving admin state for user {self.id}...")

        with open(self.ADMIN_STATE, "w") as d:
            data: T_admin_file = { "admin": is_admin }
            json.dump(data, d)

        USER_LOGGER.debug("Finished saving admin state!")

    def edit(self, new_username: str | None, new_password: str | None, make_admin: bool) -> None:
        if new_username is not None:
            self.username_utf8 = new_username
            self.__save_username_b64(str_to_base64(self.username_utf8))

        if new_password is not None:
            hash = bcrypt.hashpw(new_password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
            self.password_hashed = hash
            self.__save_password_hashed(hash)

        if make_admin is not self.admin:
            self.admin = make_admin
            self.__save_admin_state(self.admin)

    def delete_files(self) -> None:
        shutil.rmtree(self.DATA_FOLDER)