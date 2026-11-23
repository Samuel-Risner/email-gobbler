import os, hashlib
from pathlib import Path

MAIN_DIR = Path(__file__, "..").resolve().parent

CSP_BASE = os.path.join(MAIN_DIR, "server_data", "csp", "csp.base.html")
CSP_OUTPUT = os.path.join(MAIN_DIR, "server_data", "csp", "csp.html")

JS_IN = os.path.join(MAIN_DIR, "static")

to_append = ";"
info: str = ""

def add_js(cur_dir: str) -> None:
    added_foldername = False

    for file in Path(cur_dir).iterdir():
        if file.is_file():
            if file.name.endswith(".js"):
                if not added_foldername:
                    added_foldername = True
                    global info
                    info += f"\n<<< {cur_dir} >>>\n"

                info += f"\t{file.name}\n"

                with open(os.path.join(cur_dir, file.name), "r") as d:
                    global to_append
                    to_append = " " + "sha256-" + hashlib.sha256(d.read().encode("utf-8")).hexdigest() + to_append

    for folder in Path(cur_dir).iterdir():
        if folder.is_dir():
            add_js(os.path.join(cur_dir, folder.name))

add_js(JS_IN)

print(info.strip())

to_write = ""

with open(CSP_BASE, "r") as d:
    to_write = d.read()

with open(CSP_OUTPUT, "w") as d:
    d.write(to_write + to_append)