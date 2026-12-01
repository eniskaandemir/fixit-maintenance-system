import secrets

from flask import (
    Blueprint, abort, g, redirect, render_template, request, session, url_for
)
from werkzeug.security import check_password_hash

from .db import get_user_by_email, get_user_by_id

bp = Blueprint("auth", __name__)


def csrf_token():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return session["csrf_token"]


def check_csrf():
    expected = session.get("csrf_token")
    supplied = request.form.get("csrf_token", "")
    if not expected or not secrets.compare_digest(
        expected.encode("utf-8"), supplied.encode("utf-8")
    ):
        abort(400)


@bp.before_app_request
def load_logged_in_user():
    user_id = session.get("user_id")
    g.user = get_user_by_id(user_id) if user_id is not None else None


@bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        check_csrf()
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        user = get_user_by_email(email)

        if user is not None and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            return redirect(url_for("auth.account"))

        error = "Invalid email or password."

    return render_template("login.html", error=error, csrf_token=csrf_token()), (
        401 if error else 200
    )


@bp.get("/account")
def account():
    if g.user is None:
        return redirect(url_for("auth.login"))
    return render_template("account.html", user=g.user, csrf_token=csrf_token())


@bp.post("/logout")
def logout():
    check_csrf()
    session.clear()
    return redirect(url_for("auth.login"))
