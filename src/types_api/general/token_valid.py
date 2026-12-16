from typing import Literal, TypedDict


class _T_API_TokenValid_Res_success(TypedDict):
    success: Literal[True]
    errMsg: Literal[None]
    valid: bool

class _T_API_TokenValid_Res_error(TypedDict):
    success: Literal[False]
    errMsg: str
    valid: Literal[False]

type T_API_TokenValid_Res = _T_API_TokenValid_Res_success | _T_API_TokenValid_Res_error