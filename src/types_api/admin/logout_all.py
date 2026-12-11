from typing import Literal, TypedDict


class _T_API_Admin_LogoutAll_Res_success(TypedDict):
    success: Literal[True]
    errMsg: Literal[None]

class _T_API_Admin_LogoutAll_Res_error(TypedDict):
    success: Literal[False]
    errMsg: str

type T_API_Admin_LogoutAll_Res = _T_API_Admin_LogoutAll_Res_success | _T_API_Admin_LogoutAll_Res_error