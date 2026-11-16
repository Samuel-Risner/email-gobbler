from pathlib import Path
import os

APP_DIR = Path(__file__, "..").resolve().parent

TEMPLATES_DIR = os.path.join(APP_DIR, "templates")
STATIC_DIR = os.path.join(APP_DIR, "static")

print(APP_DIR)