from flask import Flask, Response, render_template, request, redirect, url_for, jsonify

from constants.cookies import AUTH_TOKEN_COOKIE_NAME
from constants.my_paths import STATIC_DIR, TEMPLATES_DIR
from handlers.user_handler import UserHandler
from handlers.auth_handler import AUTH_USERNAME_COOKIE_NAME, AuthHandler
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

@app.route("/api/login", methods=["POST"])
def login():
    username_utf8 = request.form.get("username")
    password = request.form.get("password")

    if username_utf8 is None or password is None:
        return jsonify({ "success": False, "errMsg": "Missing password and/or username" })

    token = auth_handler.authenticate(user_handler, username_utf8, password)

    if token is None:
        return jsonify({ "success": False, "errMsg": "Authentication failed" })

    res = jsonify({ "success": True, "errMsg": None })
    res.set_cookie(AUTH_TOKEN_COOKIE_NAME, token, secure=False)
    res.set_cookie(AUTH_USERNAME_COOKIE_NAME, username_utf8, secure=False)
    return res

@app.route("/api/admin/create_user", methods=["POST"])
def api_create_user():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None or not user.admin:
        return redirect("/", 403) # 403 -> forbidden

    is_admin = request.form.get("isAdmin") == "on"

    return user_handler.API_add_user(is_admin, request.form)

@app.route("/api/admin/get_users", methods=["GET"])
def api_admin_get_users():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None or not user.admin:
        return redirect("/", 403) # 403 -> forbidden

    return jsonify({ "users": user_handler.get_users(), "curUser": user.name_utf8 })

@app.route("/api/admin/edit_user", methods=["POST"])
def api_edit_user():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None or not user.admin:
        return redirect("/", 403) # 403 -> forbidden

    print(request.form)

    # res = user_handler.edit_user(
    #     request.form.get("newUsername"),
    #     request.form.get("newPassword"),
    #     request.form.get("make_admin"),
    #     user
    # )

    return jsonify({})

if __name__ == "__main__":
    app.run(port=5000, host="127.0.0.1", debug=True)