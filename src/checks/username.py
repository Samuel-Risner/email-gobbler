from json_contents_checker import Checker # pyright: ignore[reportMissingTypeStubs]

from constants.username import USERNAME_MAX_LEN, USERNAME_MIN_LEN, USERNAME_VALID_CHARS, USERNAME_VALID_CHARS_HUMAN_READABLE


def create_username_check(key: str) -> Checker:
    return (Checker().inspect_key(key, f"Missing key {key}")
        .as_str("Username is not a string")
        .min_len(USERNAME_MIN_LEN, "Username too short (min length: {constraint})")
        .max_len(USERNAME_MAX_LEN, "Username too long (min length: {constraint})")
        .only_chars(USERNAME_VALID_CHARS, f"Username contains invalid characters (valid ones are {USERNAME_VALID_CHARS_HUMAN_READABLE})")
        .finish()
    )

CHECK_username = create_username_check("username")
CHECK_old_username = create_username_check("oldUsername")
CHECK_new_username = create_username_check("newUsername")