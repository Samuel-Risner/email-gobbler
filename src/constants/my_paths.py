from pathlib import Path
import os

APP_DIR = Path(__file__, "..", "..").resolve().parent

TEMPLATES_DIR = os.path.join(APP_DIR, "templates")
STATIC_DIR = os.path.join(APP_DIR, "static")

SERVER_DATA_FOLDER = os.path.join(APP_DIR, "server_data")
CSP_FILE = os.path.join(SERVER_DATA_FOLDER, "csp", "csp.html")

LOG_DIR = os.path.join(APP_DIR, "logs")
SETUP_LOG_FILE = os.path.join(LOG_DIR, "setup.log")
USER_HANDLER_LOG_FILE = os.path.join(LOG_DIR, "user_handler.log")
USERS_LOG_FILE = os.path.join(LOG_DIR, "users.log")

DATA_DIR = os.path.join(APP_DIR, "data")
USER_IDS_FILE = os.path.join(DATA_DIR, "users.json")
USER_ID_COUNTER_FILE = os.path.join(DATA_DIR, "user_id_counter.json")

USER_DATA_DIR = os.path.join(DATA_DIR, "user_data")
USER_AUTH_TOKEN_FILENAME = "auth_tokens.json"
USER_USERNAME_FILENAME = "username.b64.txt"
USER_PASSWORD_FILENAME = "password.encrypted.txt"
USER_ADMIN_STATE_FILENAME = "admin.json"