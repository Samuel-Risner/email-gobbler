from flask import Flask, Response, render_template, request, redirect, url_for, jsonify

from constants.cookies import AUTH_TOKEN_COOKIE_NAME
from constants.my_paths import STATIC_DIR, TEMPLATES_DIR
from handlers.error_handler import ErrorHandler
from handlers.user_handler import UserHandler
from handlers.auth_handler import AUTH_USERNAME_COOKIE_NAME, AuthHandler
from helpers.load_csp import load_csp
from types_api.admin.create_user import T_API_CreateUser_Res
from types_api.admin.delete_user import T_API_DeleteUser_Res
from types_api.admin.edit_user import T_API_EditUser_Res
from types_api.admin.get_users import T_API_GetUsers_Res
from types_api.admin.logout_all import T_API_Admin_LogoutAll_Res
from types_api.general.token_valid import T_API_TokenValid_Res

error_handler = ErrorHandler()
user_handler = UserHandler(error_handler)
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

#
# - general api
#

@app.route("/api/login", methods=["POST"])
def api_login():
    username_utf8 = request.form.get("username")
    password = request.form.get("password")

    if username_utf8 is None or password is None:
        return jsonify({ "success": False, "errMsg": "Missing password and/or username" })

    token = auth_handler.authenticate_pswd(user_handler, username_utf8, password)

    if token is None:
        return jsonify({ "success": False, "errMsg": "Authentication failed" })

    res = jsonify({ "success": True, "errMsg": None })
    res.set_cookie(AUTH_TOKEN_COOKIE_NAME, token, secure=False)
    res.set_cookie(AUTH_USERNAME_COOKIE_NAME, username_utf8, secure=False)
    return res

@app.route("/api/logout", methods=["GET"])
def api_logout():
    res_py = auth_handler.api_logout_self(request.cookies)
    res_flask = jsonify(res_py)

    res_flask.delete_cookie(AUTH_TOKEN_COOKIE_NAME)
    res_flask.delete_cookie(AUTH_USERNAME_COOKIE_NAME)
    
    return res_flask
    
@app.route("/api/logout_all", methods=["GET"])
def api_logout_all():
    res_py = auth_handler.api_logout_all_self(request.cookies)
    res_flask = jsonify(res_py)

    res_flask.delete_cookie(AUTH_TOKEN_COOKIE_NAME)
    res_flask.delete_cookie(AUTH_USERNAME_COOKIE_NAME)
    
    return res_flask

@app.route("/api/logout_fetch", methods=["POST"])
def api_logout_fetch():
    return jsonify(auth_handler.api_logout_fetch(request.form))

@app.route("/api/token_valid", methods=["POST"])
def api_token_valid():
    username_utf8 = request.form.get("username")
    token = request.form.get("token")

    if username_utf8 is None or token is None:
        res: T_API_TokenValid_Res = { "success": False, "errMsg": "Missing password and/or username", "valid": False }
        return jsonify(res)

    res: T_API_TokenValid_Res = { "success": True, "errMsg": None, "valid": auth_handler.is_authenticated_token(username_utf8, token) }
    return jsonify(res)

#
# admin api
#

@app.route("/api/admin/create_user", methods=["POST"])
def api_admin_create_user():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None or not user.admin:
        res: T_API_CreateUser_Res = { "success": False, "errMsg": "Missing admin privileges" }
        return jsonify(res)

    is_admin = request.form.get("isAdmin") == "on"

    return jsonify(user_handler.API_create_user(is_admin, request.form, auth_handler, error_handler))

@app.route("/api/admin/get_users", methods=["GET"])
def api_admin_get_users():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None or not user.admin:
        res: T_API_GetUsers_Res = { "success": False, "users": [] }
        return jsonify(res)

    return jsonify(user_handler.API_get_users(auth_handler))

@app.route("/api/admin/edit_user", methods=["POST"])
def api_admin_edit_user():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None or not user.admin:
        res: T_API_EditUser_Res = { "success": False, "errMsg": "Missing admin privileges" }
        return jsonify(res)

    make_admin = request.form.get("makeAdmin") == "on"

    return jsonify(user_handler.API_edit_user(make_admin, request.form, user, auth_handler))

@app.route("/api/admin/logout_all", methods=["POST"])
def api_admin_logout_all():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None or not user.admin:
        res: T_API_Admin_LogoutAll_Res = { "success": False, "errMsg": "Missing admin privileges" }
        return jsonify(res)

    return jsonify(user_handler.API_logout_all(request.form, auth_handler))

@app.route("/api/admin/delete_user", methods=["POST"])
def api_admin_delete_user():
    user = auth_handler.is_authenticated_cookie(request.cookies)

    if user is None or not user.admin:
        res: T_API_DeleteUser_Res = { "success": False, "errMsg": "Missing admin privileges" }
        return jsonify(res)

    return jsonify(user_handler.API_delete_user(request.form, auth_handler, user))

if __name__ == "__main__":
    app.run(port=5000, host="127.0.0.1", debug=True)