from json_contents_checker import Checker # pyright: ignore[reportMissingTypeStubs]

from constants.password import PASSWORD_MAX_LEN, PASSWORD_MIN_LEN


def create_password_check(key: str) -> Checker:
    return (Checker().inspect_key(key, f"Missing key {key}")
        .as_str("Password is not a string")
        .min_len(PASSWORD_MIN_LEN, "Password too short (min length: {constraint})")
        .max_len(PASSWORD_MAX_LEN, "Password too long (min length: {constraint})")
        .finish()
    )

CHECK_password = create_password_check("password")
CHECK_new_password = create_password_check("newPassword")