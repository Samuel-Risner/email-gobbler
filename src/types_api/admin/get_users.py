from typing import TypedDict

class _User(TypedDict):
    name: str
    admin: bool

class T_API_GetUsers_Res(TypedDict):
    success: bool
    users: list[_User]
