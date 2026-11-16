from pathlib import Path
import os

APP_DIR = Path(__file__, "..", "..").resolve().parent

TEMPLATES_DIR = os.path.join(APP_DIR, "templates")
STATIC_DIR = os.path.join(APP_DIR, "static")
LOG_DIR = os.path.join(APP_DIR, "logs")

SETUP_LOG_FILE = os.path.join(LOG_DIR, "setup.log")