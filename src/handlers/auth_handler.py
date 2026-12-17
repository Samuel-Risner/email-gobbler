from typing import TypedDict
import time, uuid

import bcrypt

from constants.cookies import AUTH_TOKEN_COOKIE_NAME, AUTH_USERNAME_COOKIE_NAME
from handlers.auth_token import AuthToken
from handlers.user import User
from handlers.user_handler import UserHandler
from types_api.general.logout import T_API_Logout_Res
from types_api.general.logout_all import T_API_LogoutAll_Res
from types_api.general.logout_fetch import T_API_LogoutFetch_Res


class T_user_data(TypedDict):
    user: User
    tokens: list[AuthToken]


class AuthHandler:

    def __init__(self, users: list[User]) -> None:
        self.user_map: dict[str, T_user_data] = dict()

        for user in users:
            self.user_map[user.username_utf8] = {
                "user": user,
                "tokens": user.load_auth_tokens()
            }

    def __create_auth_token(self) -> AuthToken:
        token = str(uuid.uuid4())
        timestamp = int(time.time())

        return AuthToken(token, timestamp)

    def authenticate_pswd(self, user_handler: UserHandler, name_utf8: str, pswd: str) -> None | str:
        # TODO: add protection for hashing

        user = user_handler.find_user(name_utf8)

        if user is None:
            return None

        if not bcrypt.checkpw(pswd.encode("utf-8"), user.password_hashed.encode()):
            return None

        auth_token = self.__create_auth_token()
        data = self.user_map.get(name_utf8)

        if data is None:
            self.user_map[name_utf8] = {
                "user": user,
                "tokens": [auth_token]
            }

            user.save_auth_tokens([auth_token])

        else:
            data["tokens"].append(auth_token)
            user.save_auth_tokens(data["tokens"])
        
        return auth_token.token
    
    def __is_authenticated(self, name_utf8: str, token: str) -> None | User:
        data = self.user_map.get(name_utf8)

        if data is None:
            return None

        for t in data["tokens"]:
            if t.token == token:
                return data["user"]
        
        return None

    def is_authenticated_cookie(self, flask_cookie_dict: dict[str, str]) -> None | User:
        token = flask_cookie_dict.get(AUTH_TOKEN_COOKIE_NAME)
        username = flask_cookie_dict.get(AUTH_USERNAME_COOKIE_NAME)

        if token is None or username is None:
            return None

        return self.__is_authenticated(username, token)

    def is_authenticated_token(self, username: str, token: str) -> bool:
        data = self.user_map.get(username)

        if data is None: return False

        for t in data["tokens"]:
            if t.token == token:
                return True

        return False

    def add_user(self, user: User) -> None:
        self.user_map[user.username_utf8] = {
            "user": user,
            "tokens": []
        }

        user.save_auth_tokens([])

    def logout_all_admin(self, user: User) -> bool:
        if user.username_utf8 not in self.user_map: return False

        self.user_map[user.username_utf8]["tokens"] = []
        user.save_auth_tokens([])

        return True

    def logout_and_add(self, old_username: str, old_user: User, new_username: str, new_user: User):
        del self.user_map[old_username]
        old_user.save_auth_tokens([])
        self.user_map[new_username] = { "user": new_user, "tokens": [] }

    def delete_user(self, user: User) -> None:
        if user.username_utf8 not in self.user_map: return None
        del self.user_map[user.username_utf8]
        user.save_auth_tokens([])

    def get_sessions_count(self, user: User) -> int:
        u = self.user_map.get(user.username_utf8)
        if u is None: return -1
        return len(u["tokens"])

    def api_logout_self(self, flask_cookie_dict: dict[str, str]) -> T_API_Logout_Res:
        token = flask_cookie_dict.get(AUTH_TOKEN_COOKIE_NAME)
        username = flask_cookie_dict.get(AUTH_USERNAME_COOKIE_NAME)

        if token is None or username is None:
            return { "success": False, "errMsg": "Missing cookie(s)" }

        user_data = self.user_map.get(username)
        if user_data is None:
            return { "success": False, "errMsg": "Authentication error" }

        for t in user_data["tokens"]:
            if t.token == token:
                # remove token
                user_data["tokens"].remove(t)
                user_data["user"].save_auth_tokens(user_data["tokens"])
                return { "success": True, "errMsg": None }
        
        # token could not be found
        return { "success": False, "errMsg": "Invalid token" }

    def api_logout_all_self(self, flask_cookie_dict: dict[str, str]) -> T_API_LogoutAll_Res:
        token = flask_cookie_dict.get(AUTH_TOKEN_COOKIE_NAME)
        username = flask_cookie_dict.get(AUTH_USERNAME_COOKIE_NAME)

        if token is None or username is None:
            return { "success": False, "errMsg": "Missing cookie(s)" }

        user_data = self.user_map.get(username)
        if user_data is None:
            return { "success": False, "errMsg": "Authentication error" }

        for t in user_data["tokens"]:
            if t.token == token:
                user_data["tokens"] = []
                user_data["user"].save_auth_tokens([])
                return { "success": True, "errMsg": None }

        return { "success": False, "errMsg": "Invalid token" }

    def api_logout_fetch(self, flask_form: dict[str, str]) -> T_API_LogoutFetch_Res:
        username = flask_form.get("username")
        token = flask_form.get("token")

        if username is None:
            return { "success": False, "errMsg": "Missing username" }

        if token is None:
            return { "success": False, "errMsg": "Missing token" }

        data = self.user_map.get(username)

        if data is None:
            return { "success": False, "errMsg": "User does not exist" }

        for t in data["tokens"]:
            if t.token == token:
                data["tokens"].remove(t)
                data["user"].save_auth_tokens(data["tokens"])

                return { "success": True, "errMsg": None }

        return { "success": False, "errMsg": "Token does not exist" }