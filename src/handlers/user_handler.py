from __future__ import annotations
from typing import TYPE_CHECKING, TypedDict
import json
from pathlib import Path

import bcrypt

from checks.password import CHECK_new_password, CHECK_password
from checks.username import CHECK_new_username, CHECK_old_username, CHECK_username
from constants.my_paths import USER_ID_COUNTER_FILE, USERS_FILE
from constants.loggerinos import USER_HANDLER_LOGGER
from handlers.user import User
from helpers.b64 import b64_to_str, str_to_base64
from types_api.admin.create_user import T_API_CreateUser_Res
from types_api.admin.delete_user import T_API_DeleteUser_Res
from types_api.admin.edit_user import T_API_EditUser_Res
from types_api.admin.get_users import T_API_GetUsers_Res
from types_api.admin.logout_all import T_API_Admin_LogoutAll_Res

if TYPE_CHECKING:
    from handlers.auth_handler import AuthHandler

class T_user_data(TypedDict):
    name_b64: str
    pswd_hash: str
    id: int
    admin: bool

type T_user_data_list = list[T_user_data]

class T_get_users_obj(TypedDict):
    name: str
    admin: bool

class UserHandler:

    def __init__(self) -> None:
        self.users: list[User] = []
        self.user_id_counter = 0

        self.__load_user_data()
        self.__load_user_id_counter()

        if len(self.users) == 0:
            self.add_user("admin", "pswd", True)

    def find_user(self, name_utf8: str) -> User | None:
        for user in self.users:
            if user.name_utf8 == name_utf8:
                return user

        return None

    def __user_exists(self, name_utf8: str) -> bool:
        return self.find_user(name_utf8) is not None

    def __create_user(self, name_utf8: str, pswd: str, admin: bool) -> User:
        hash = bcrypt.hashpw(pswd.encode("utf-8"), bcrypt.gensalt())

        user = User(
            name_utf8,
            hash.decode("utf-8"),
            self.__increment_and_save_user_id_counter(),
            admin,
        )

        self.users.append(user)
        self.__save_user_data()

        return user

    def API_create_user(self, is_admin: bool, request_form: dict[str, str], auth_handler: AuthHandler) -> T_API_CreateUser_Res:
        data = { "username": "", "password": "" }

        username_res = CHECK_username.check_flask_args(request_form, data)
        password_res = CHECK_password.check_flask_args(request_form, data)

        if username_res is not None: return { "success": False, "errMsg": username_res["error"] or "Error parsing username"}
        if password_res is not None: return { "success": False, "errMsg": password_res["error"] or "Error parsing password"}

        if self.__user_exists(data["username"]): return { "success": False, "errMsg": "User already exists" }

        user = self.__create_user(data["username"], data["password"], is_admin)
        auth_handler.add_user(user)

        return { "success": True, "errMsg": None }

    def API_get_users(self, auth_handler: AuthHandler) -> T_API_GetUsers_Res:
            res: T_API_GetUsers_Res = { "users": [], "success": True }
    
            for user in self.users:
                res["users"].append({
                    "name": user.name_utf8,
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
        if data["oldUsername"] == src_admin.name_utf8:
            make_admin = True

        # check if new username already exists (if required)
        if data["newUsername"] is not None:
            if self.__user_exists(data["newUsername"]): return { "success": False, "errMsg": "Username already exists" }

        target_user.edit(data["newUsername"], data["newPassword"], make_admin)
        self.__save_user_data()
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

        if src_admin.name_utf8 == user.name_utf8: return { "success": False, "errMsg": "Users may not delete themselves" }

        auth_handler.delete_user(user)
        self.users.remove(user)
        self.__save_user_data()
        user.delete_files()

        return { "success": True, "errMsg": None }

    # TODO: remove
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
