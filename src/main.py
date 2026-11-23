from flask import Flask, Response, render_template, request, redirect, url_for

from constants.cookies import AUTH_TOKEN_COOKIE_NAME
from constants.my_paths import STATIC_DIR, TEMPLATES_DIR
from handlers.user_handler import UserHandler
from handlers.auth_handler import AUTH_USER_COOKIE_NAME, AuthHandler
from helpers.load_csp import load_csp

user_handler = UserHandler()
auth_handler = AuthHandler(user_handler.users)

app = Flask(
    __name__,
    template_folder=TEMPLATES_DIR,
    static_folder=STATIC_DIR
)

CSP = load_csp()

@app.after_request
def add_csp_headers(response: Response):
    response.headers["Content-Security-Policy"] = CSP
    return response

@app.route("/")
def index():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None and request.args.get("login") is None:
        return redirect(url_for("index", login="required"), 302)

    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username_utf8 = request.form.get("username")
        password = request.form.get("password")

        if username_utf8 is None or password is None:
            return render_template("login.html", err_msg="Invalid request") # TODO: response code 400

        token = auth_handler.authenticate(user_handler, username_utf8, password)

        if token is None:
            return render_template("login.html", err_msg="Username does not exist/is incorrect or password does not match")

        res = redirect("/", 302)
        res.set_cookie(AUTH_TOKEN_COOKIE_NAME, token)
        res.set_cookie(AUTH_USER_COOKIE_NAME, username_utf8)
        return res
    
    return render_template("login.html")

@app.route("/api/create_user", methods=["POST"])
def api_create_user():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None or not user.admin:
        redirect("/", 403) # 403 -> forbidden

    return render_template("debug/create_user.html")

if __name__ == "__main__":
    app.run(port=5000, host="127.0.0.1", debug=True)