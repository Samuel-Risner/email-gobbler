import os, shutil
from pathlib import Path

MAIN_DIR = Path(__file__, "..").resolve().parent

HTML_INDEX_FILE = os.path.join(MAIN_DIR, "static", "react", "index.html")
TARGET_HTML_INDEX_FILE = os.path.join(MAIN_DIR, "templates", "index.html")

os.remove(TARGET_HTML_INDEX_FILE)
shutil.move(HTML_INDEX_FILE, TARGET_HTML_INDEX_FILE)