const CONSTANTS = {
    COOKIES: {
        // Server equivalent: src/constants/cookies.py
        AUTH_TOKEN_COOKIE_NAME: "__auth_token",
        AUTH_USERNAME_COOKIE_NAME: "__auth_user",

        COOKIE_LS_KEY: "__cookies",
    },
    BASE_URL: "http://localhost:5000",
    USER_INPUT: {
        USERNAME: { // Server equivalent: src/constants/username.py
            MIN_LEN: 4,
            MAX_LEN: 32,
            USERNAME_VALID_CHARS: "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_.",
            USERNAME_VALID_CHARS_HUMAN_READABLE: 'a-z, A-Z, 0-9 "-", "_" and "."'
        },
        PASSWORD: { // Server equivalent: src/constants/password.py
            MIN_LEN: 8,
            MAX_LEN: 128
        }
    }
}

export default CONSTANTS;