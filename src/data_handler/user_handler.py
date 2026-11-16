import json
from pathlib import Path
from typing import TypedDict

import bcrypt

from constants.my_paths import USERS_FILE
from constants.loggerinos import USERS_LOGGER
from helpers.b64 import b64_to_str, str_to_base64

class T_user_data(TypedDict):
    name_b64: str
    pswd_hash: str
    admin: bool

type T_user_data_list = list[T_user_data]

class User:

    def __init__(self, name_utf8: str, pswd_hash: str, admin: bool) -> None:
        self.name_utf8 = name_utf8
        self.pswd_hash = pswd_hash
        self.admin = admin

class UserHandler:

    def __init__(self) -> None:
        self.users: list[User] = []

        self.__load_user_data()

    def __find_user(self, name_utf8: str) -> User | None:
        for user in self.users:
            if user.name_utf8 == name_utf8:
                return user

        return None

    def __user_exists(self, name_utf8: str) -> bool:
        return self.__find_user(name_utf8) is not None

    def pswd_matches(self, name_utf8: str, pswd: str) -> bool:
        USERS_LOGGER.debug("Checking if password matches...")

        user = self.__find_user(name_utf8)

        if user is None:
            USERS_LOGGER.debug("Cold not find user (will not check if passwords match)")
            return False

        res = bcrypt.checkpw(pswd.encode(), user.pswd_hash.encode())

        USERS_LOGGER.debug(f"Finished checking if passwords match! (Result: {res})")

        return res

    def change_pswd(self, name_utf8: str, old_pswd: str, new_pswd: str) -> bool:
        USERS_LOGGER.debug("Starting to change password...")

        user = self.__find_user(name_utf8)

        if user is None:
            USERS_LOGGER.debug("Cold not find user (will not change password)")
            return False

        if not bcrypt.checkpw(new_pswd.encode(), user.pswd_hash.encode()):
            USERS_LOGGER.debug("Passwords do not match (will not change password)")
            return False

        hash = bcrypt.hashpw(new_pswd.encode("utf-8"), bcrypt.gensalt())

        user.pswd_hash = hash.decode("utf8")

        self.__save_user_data()

        USERS_LOGGER.debug("Successfully changed password!")

        return True
        
    def add_user(self, name_utf8: str, pswd: str, admin: bool) -> bool:
        USERS_LOGGER.debug("Creating new user...")

        if self.__user_exists(name_utf8):
            USERS_LOGGER.debug("Could not create user, name already exists")
            return False

        hash = bcrypt.hashpw(pswd.encode("utf-8"), bcrypt.gensalt())

        self.users.append(User(
            name_utf8,
            hash.decode("utf-8"),
            admin,
        ))

        self.__save_user_data()

        USERS_LOGGER.debug("Successfully created new user!")

        return True

    def __load_user_data(self) -> None:
        USERS_LOGGER.debug("Loading user data from file...")

        if not Path(USERS_FILE).exists():
            USERS_LOGGER.debug("Users file does not exist yet, creating it...")

            with open(USERS_FILE, "w") as d:
                d.write("[]")

            USERS_LOGGER.debug("Created users file! (Finished loading user data)")
            return

        with open(USERS_FILE, "r") as d:
            res: T_user_data_list = json.load(d)

        for u in res:
            self.users.append(User(
                b64_to_str(u["name_b64"]),
                u["pswd_hash"],
                u["admin"],
            ))

        USERS_LOGGER.debug("Finished loading user data from file!")

    def __save_user_data(self) -> None:
        USERS_LOGGER.debug("Saving user data to file...")

        res: T_user_data_list = []

        for u in self.users:
            res.append({
                "name_b64": str_to_base64(u.name_utf8),
                "pswd_hash": u.pswd_hash,
                "admin": u.admin,
            })

        with open(USERS_FILE, "w") as d:
            json.dump(res, d)

        USERS_LOGGER.debug("Finished saving user data to file!")