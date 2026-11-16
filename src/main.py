# from flask import Flask, render_template

# from src.constants.loggerinos import SETUP_LOGGER
# from src.constants.my_paths import TEMPLATES_DIR, STATIC_DIR

from data_handler.user_handler import UserHandler

user_handler = UserHandler()

# app = Flask(
#     __name__,
#     template_folder=TEMPLATES_DIR,
#     static_folder=STATIC_DIR
# )

# @app.route("/")
# def index():
#     return render_template("index.html")

# app.run(port=5000, host="127.0.0.1", debug=True)