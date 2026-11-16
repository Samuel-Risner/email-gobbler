import time, uuid

import bcrypt

from handlers.user import AuthToken, User
from main import UserHandler


class AuthHandler:

    def __init__(self, users: list[User]) -> None:
        self.user_map: dict[str, list[AuthToken]] = dict()

        for user in users:
            self.user_map[user.name_utf8] = user.load_auth_tokens()

    def __create_auth_token(self) -> AuthToken:
        token = str(uuid.uuid4())
        timestamp = int(time.time())

        return AuthToken(token, timestamp)

    def authenticate_pswd(self, user_handler: UserHandler, name_utf8: str, pswd: str) -> None | str:
        user = user_handler.find_user(name_utf8)

        if user is None:
            return None

        if not bcrypt.checkpw(pswd.encode(), user.pswd_hash.encode()):
            return None

        auth_token = self.__create_auth_token()
        all_tokens = self.user_map.get(name_utf8)

        if all_tokens is None:
            self.user_map[name_utf8] = [auth_token]
            user.save_auth_tokens([auth_token])

        else:
            all_tokens.append(auth_token)
            user.save_auth_tokens(all_tokens)
        
        return auth_token.token

    def is_authenticated(self, name_utf8: str, token: str) -> bool:
        all_tokens = self.user_map.get(name_utf8)

        if all_tokens is None:
            return False

        for t in all_tokens:
            if t.token == token:
                return True
            
        return False