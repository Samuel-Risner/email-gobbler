from __future__ import annotations
from typing import TYPE_CHECKING, TypedDict
import json
from pathlib import Path

import bcrypt

from checks.password import CHECK_new_password, CHECK_password
from checks.username import CHECK_new_username, CHECK_old_username, CHECK_username
from constants.my_paths import USER_ID_COUNTER_FILE, USER_IDS_FILE
from constants.loggerinos import USER_HANDLER_LOGGER
from handlers.error_handler import ErrorHandler
from handlers.user import User
from types_api.admin.create_user import T_API_CreateUser_Res
from types_api.admin.delete_user import T_API_DeleteUser_Res
from types_api.admin.edit_user import T_API_EditUser_Res
from types_api.admin.get_users import T_API_GetUsers_Res
from types_api.admin.logout_all import T_API_Admin_LogoutAll_Res

if TYPE_CHECKING:
    from handlers.auth_handler import AuthHandler


class T_user_id_counter_file(TypedDict):
    user_id_counter: int


class UserHandler:

    def __init__(self, error_handler: ErrorHandler) -> None:
        self.users: list[User] = self.__init_users(error_handler)
        self.user_id_counter = self.__load_user_id_counter()

        if len(self.users) == 0:
            self.users.append(self.__create_user("admin", "pswd", True, error_handler))

    def find_user(self, username_utf8: str) -> User | None:
        """Checks if an user with the passed name exists and returns it if it does.
        Otherwise `None` is returned."""

        for user in self.users:
            if user.username_utf8 == username_utf8:
                return user

        return None

    def __create_user(self, username_utf8: str, password_plaintext: str, admin: bool, error_handler: ErrorHandler) -> User:
        """Creates a new user and returns it."""

        USER_HANDLER_LOGGER.debug("Creating a new user...")

        hash = bcrypt.hashpw(password_plaintext.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

        user = User(
            self.__increment_and_save_user_id_counter(),
            {
                "username_utf8": username_utf8,
                "password_hashed": hash,
                "admin": admin
            },
            error_handler
        )

        self.users.append(user)
        self.__save_user_ids()

        USER_HANDLER_LOGGER.debug("Finished creating a new user!")

        return user

    #
    # api
    #

    def API_create_user(self, is_admin: bool, request_form: dict[str, str], auth_handler: AuthHandler, error_handler: ErrorHandler) -> T_API_CreateUser_Res:
        data = { "username": "", "password": "" }

        username_res = CHECK_username.check_flask_args(request_form, data)
        password_res = CHECK_password.check_flask_args(request_form, data)

        if username_res is not None: return { "success": False, "errMsg": username_res["error"] or "Error parsing username"}
        if password_res is not None: return { "success": False, "errMsg": password_res["error"] or "Error parsing password"}

        if self.find_user(data["username"]) is not None: return { "success": False, "errMsg": "User already exists" }

        user = self.__create_user(data["username"], data["password"], is_admin, error_handler)
        auth_handler.add_user(user)

        return { "success": True, "errMsg": None }

    def API_get_users(self, auth_handler: AuthHandler) -> T_API_GetUsers_Res:
            res: T_API_GetUsers_Res = { "users": [], "success": True }
    
            for user in self.users:
                res["users"].append({
                    "name": user.username_utf8,
                    "admin": user.admin,
                    "sessionsCount": auth_handler.get_sessions_count(user)
                })
    
            return res

    def API_edit_user(self, make_admin: bool, request_form: dict[str, str], src_admin: User, auth_handler: AuthHandler) -> T_API_EditUser_Res:
        data: dict[str, str|None] = { "newPassword": None, "newUsername": None, "oldUsername": None }

        # old username (required)
        if request_form.get("oldUsername") is None:
            return { "success": False, "errMsg": "Missing old username" }
        else:
            res = CHECK_old_username.check_flask_args(request_form, data)

            if res is not None: return { "success": False, "errMsg": res["error"] or "Error parsing old username" }
            if data["oldUsername"] is None: return { "success": False, "errMsg": "Error parsing old username" }

        # new username (optional)
        if request_form.get("newUsername") is None or request_form.get("newUsername") == "":
            pass # username does not need to be changed
        else:
            res = CHECK_new_username.check_flask_args(request_form, data)

            if res is not None: return { "success": False, "errMsg": res["error"] or "Error parsing new username" }
            if data["newUsername"] is None: return { "success": False, "errMsg": "Error parsing new username" }

        # new password (optional)
        if request_form.get("newPassword") is None or request_form.get("newPassword") == "":
            pass # password does not need to be changed
        else:
            res = CHECK_new_password.check_flask_args(request_form, data)

            if res is not None: return { "success": False, "errMsg": res["error"] or "Error parsing new password" }
            if data["newPassword"] is None: return { "success": False, "errMsg": "Error parsing new password" }

        target_user = self.find_user(data["oldUsername"])
        if target_user is None: return { "success": False, "errMsg": "User does not exist" }

        # prevent admin change if user wants to remove their own privileges
        if data["oldUsername"] == src_admin.username_utf8:
            make_admin = True

        # check if new username already exists (if required)
        if data["newUsername"] is not None:
            if self.find_user(data["newUsername"]) is not None: return { "success": False, "errMsg": "Username already exists" }

        target_user.edit(data["newUsername"], data["newPassword"], make_admin)
        self.__save_user_ids()
        auth_handler.logout_and_add(
            data["oldUsername"],
            target_user,
            data["newUsername"] or data["oldUsername"],
            target_user
        )

        return { "success": True, "errMsg": None }

    def API_logout_all(self, request_form: dict[str, str], auth_handler: AuthHandler) -> T_API_Admin_LogoutAll_Res:
        data: dict[str, str|None] = { "username": None }
        c_res = CHECK_username.check_flask_args(request_form, data)
    
        if c_res is not None: return { "success": False, "errMsg": c_res["error"] or "Error parsing username" }
        if data["username"] is None: return { "success": False, "errMsg": "Error parsing username" }
    
        user = self.find_user(data["username"])
        if user is None: return { "success": False, "errMsg": "User does not exist" }
    
        l_res = auth_handler.logout_all_admin(user)

        if l_res:
            return { "success": True, "errMsg": None }
        else:
            return { "success": False, "errMsg": "Logout failed" }

    def API_delete_user(self, request_form: dict[str, str], auth_handler: AuthHandler, src_admin: User) -> T_API_DeleteUser_Res:
        data: dict[str, str|None] = { "username": None }
        c_res = CHECK_username.check_flask_args(request_form, data)

        if c_res is not None: return { "success": False, "errMsg": c_res["error"] or "Error parsing username" }
        if data["username"] is None: return { "success": False, "errMsg": "Error parsing username" }

        user = self.find_user(data["username"])
        if user is None: return { "success": False, "errMsg": "User does not exist" }

        if src_admin.username_utf8 == user.username_utf8: return { "success": False, "errMsg": "Users may not delete themselves" }

        auth_handler.delete_user(user)
        self.users.remove(user)
        self.__save_user_ids()
        user.delete_files()

        return { "success": True, "errMsg": None }

    def __load_user_ids(self) -> list[int]:
        """Loads the user ids from their file.
        If the file does not exist it is initialized with an empty list and the same is then also returned."""

        USER_HANDLER_LOGGER.debug("Loading user ids...")

        if not Path(USER_IDS_FILE).exists():
            USER_HANDLER_LOGGER.debug("User ids file does not exist yet, creating it...")

            with open(USER_IDS_FILE, "w") as d:
                json.dump([], d)

            USER_HANDLER_LOGGER.debug("Created user ids file! (Finished loading user ids)")

            return []

        with open(USER_IDS_FILE, "r") as d:
            data: list[int] = json.load(d)

        USER_HANDLER_LOGGER.debug("Finished loading user ids from file!")

        return data

    def __save_user_ids(self) -> None:
        """Saves the user ids to their file."""

        USER_HANDLER_LOGGER.debug("Saving user ids...")

        res: list[int] = []

        for user in self.users:
            res.append(user.id)

        with open(USER_IDS_FILE, "w") as d:
            json.dump(res, d)

        USER_HANDLER_LOGGER.debug("Finished saving user ids!")

    def __init_users(self, error_handler: ErrorHandler) -> list[User]:
        """Initializes the user objects via their ids and returns them (if they were initialized successfully)."""

        ids = self.__load_user_ids()
        res: list[User] = []

        for id in ids:
            try:
                user = User(id, None, error_handler)
            except FileNotFoundError:
                continue

            res.append(user)

        return res

    def __load_user_id_counter(self) -> int:
        """Loads the user id counter from file and returns it.
        If the file does not exist it is created and initialized with a counter starting at 0, then 0 is returned."""

        USER_HANDLER_LOGGER.debug("Loading user id counter...")

        if not Path(USER_ID_COUNTER_FILE).exists():
            USER_HANDLER_LOGGER.debug("User id counter file does not exist yet, creating it...")

            with open(USER_ID_COUNTER_FILE, "w") as d:
                data: T_user_id_counter_file = { "user_id_counter": 0 }
                json.dump(data, d)

            USER_HANDLER_LOGGER.debug("Created user id counter file! (Finished loading user id counter)")
            
            return 0

        with open(USER_ID_COUNTER_FILE, "r") as d:
            data: T_user_id_counter_file = json.load(d)

        user_id_counter = data["user_id_counter"]

        USER_HANDLER_LOGGER.debug("Successfully loaded user id counter!")

        return user_id_counter

    def __increment_and_save_user_id_counter(self) -> int:
        """Increments `self.user_id_counter` and saves it to its file.
        Then returns the previous value of `self.user_id_counter`."""

        USER_HANDLER_LOGGER.debug("Incrementing and saving user id counter...")

        id = self.user_id_counter
        self.user_id_counter += 1

        with open(USER_ID_COUNTER_FILE, "w") as d:
            data: T_user_id_counter_file = { "user_id_counter": self.user_id_counter }
            json.dump(data, d)

        USER_HANDLER_LOGGER.debug("Finished incrementing and saving user id counter!")

        return id
