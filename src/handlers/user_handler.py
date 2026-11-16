import json
from pathlib import Path
from typing import TypedDict

import bcrypt

from constants.my_paths import USER_ID_COUNTER_FILE, USERS_FILE
from constants.loggerinos import USER_HANDLER_LOGGER
from handlers.user import User
from helpers.b64 import b64_to_str, str_to_base64

class T_user_data(TypedDict):
    name_b64: str
    pswd_hash: str
    id: int
    admin: bool

type T_user_data_list = list[T_user_data]

# TODO: add protection for hashing

class UserHandler:

    def __init__(self) -> None:
        self.users: list[User] = []
        self.user_id_counter = 0

        self.__load_user_data()
        self.__load_user_id_counter()

    def __find_user(self, name_utf8: str) -> User | None:
        for user in self.users:
            if user.name_utf8 == name_utf8:
                return user

        return None

    def __user_exists(self, name_utf8: str) -> bool:
        return self.__find_user(name_utf8) is not None

    def pswd_matches(self, name_utf8: str, pswd: str) -> bool:
        USER_HANDLER_LOGGER.debug("Checking if password matches...")

        user = self.__find_user(name_utf8)

        if user is None:
            USER_HANDLER_LOGGER.debug("Cold not find user (will not check if passwords match)")
            return False

        res = bcrypt.checkpw(pswd.encode(), user.pswd_hash.encode())

        USER_HANDLER_LOGGER.debug(f"Finished checking if passwords match! (Result: {res})")

        return res

    def change_pswd(self, name_utf8: str, old_pswd: str, new_pswd: str) -> bool:
        USER_HANDLER_LOGGER.debug("Starting to change password...")

        user = self.__find_user(name_utf8)

        if user is None:
            USER_HANDLER_LOGGER.debug("Cold not find user (will not change password)")
            return False

        if not bcrypt.checkpw(new_pswd.encode(), user.pswd_hash.encode()):
            USER_HANDLER_LOGGER.debug("Passwords do not match (will not change password)")
            return False

        hash = bcrypt.hashpw(new_pswd.encode("utf-8"), bcrypt.gensalt())

        user.pswd_hash = hash.decode("utf8")

        self.__save_user_data()

        USER_HANDLER_LOGGER.debug("Successfully changed password!")

        return True
        
    def add_user(self, name_utf8: str, pswd: str, admin: bool) -> bool:
        USER_HANDLER_LOGGER.debug("Creating new user...")

        if self.__user_exists(name_utf8):
            USER_HANDLER_LOGGER.debug("Could not create user, name already exists")
            return False

        hash = bcrypt.hashpw(pswd.encode("utf-8"), bcrypt.gensalt())

        self.users.append(User(
            name_utf8,
            hash.decode("utf-8"),
            self.__increment_and_save_user_id_counter(),
            admin,
        ))

        self.__save_user_data()

        USER_HANDLER_LOGGER.debug("Successfully created new user!")

        return True

    def __load_user_data(self) -> None:
        USER_HANDLER_LOGGER.debug("Loading user data from file...")

        if not Path(USERS_FILE).exists():
            USER_HANDLER_LOGGER.debug("Users file does not exist yet, creating it...")

            with open(USERS_FILE, "w") as d:
                d.write(json.dumps(self.users))

            USER_HANDLER_LOGGER.debug("Created users file! (Finished loading user data)")

            return

        with open(USERS_FILE, "r") as d:
            res: T_user_data_list = json.load(d)

        for user in res:
            self.users.append(User(
                b64_to_str(user["name_b64"]),
                user["pswd_hash"],
                user["id"],
                user["admin"],
            ))

        USER_HANDLER_LOGGER.debug("Finished loading user data from file!")

    def __save_user_data(self) -> None:
        USER_HANDLER_LOGGER.debug("Saving user data to file...")

        res: T_user_data_list = []

        for user in self.users:
            res.append({
                "name_b64": str_to_base64(user.name_utf8),
                "pswd_hash": user.pswd_hash,
                "id": user.id,
                "admin": user.admin,
            })

        with open(USERS_FILE, "w") as d:
            json.dump(res, d)

        USER_HANDLER_LOGGER.debug("Finished saving user data to file!")

    def __load_user_id_counter(self) -> None:
        USER_HANDLER_LOGGER.debug("Loading user id counter...")

        if not Path(USER_ID_COUNTER_FILE).exists():
            USER_HANDLER_LOGGER.debug("User id counter file does not exist yet, creating it...")

            with open(USER_ID_COUNTER_FILE, "w") as d:
                d.write(json.dumps(self.user_id_counter))

            USER_HANDLER_LOGGER.debug("Created user id counter file! (Finished loading user id counter)")
            
            return

        with open(USER_ID_COUNTER_FILE, "r") as d:
            res: int = json.load(d)

        self.user_id_counter = res

        USER_HANDLER_LOGGER.debug("Successfully loaded user id counter!")

    def __increment_and_save_user_id_counter(self) -> int:
        USER_HANDLER_LOGGER.debug("Incrementing and saving user id counter...")

        id = self.user_id_counter
        self.user_id_counter += 1

        with open(USER_ID_COUNTER_FILE, "w") as d:
            d.write(json.dumps(self.user_id_counter))

        USER_HANDLER_LOGGER.debug("Finished incrementing and saving user id counter!")

        return id
