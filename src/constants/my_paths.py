from pathlib import Path
import os

APP_DIR = Path(__file__, "..", "..").resolve().parent

TEMPLATES_DIR = os.path.join(APP_DIR, "templates")
STATIC_DIR = os.path.join(APP_DIR, "static")
LOG_DIR = os.path.join(APP_DIR, "logs")
DATA_DIR = os.path.join(APP_DIR, "data")

SETUP_LOG_FILE = os.path.join(LOG_DIR, "setup.log")
USERS_LOG_FILE = os.path.join(LOG_DIR, "users.log")

USERS_FILE = os.path.join(DATA_DIR, "users.json")