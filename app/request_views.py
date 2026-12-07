from functools import wraps

from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from .auth import check_csrf, csrf_token
from .maintenance import (
    CATEGORIES, STATUSES, create_maintenance_request, get_request_details,
    list_requests, update_request_status,
)
from .roles import can_create_request, can_manage_requests


bp = Blueprint("maintenance", __name__, url_prefix="/requests")


def manager_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if g.user is None:
            return redirect(url_for("auth.login"))
        if not can_manage_requests(g.user["role"]):
            abort(403)
        return view(*args, **kwargs)

    return wrapped


@bp.route("/new", methods=["GET", "POST"])
def new_request():
    if g.user is None:
        return redirect(url_for("auth.login"))
    if not can_create_request(g.user["role"]):
        abort(403)

    values = {"title": "", "description": "", "category": ""}
    error = None

    if request.method == "POST":
        check_csrf()
        values = {field: request.form.get(field, "") for field in values}
        try:
            request_id = create_maintenance_request(g.user["id"], **values)
        except ValueError as exc:
            error = str(exc)
        except PermissionError:
            abort(403)
        else:
            flash(f"Maintenance request #{request_id} was submitted successfully.")
            return redirect(url_for("maintenance.my_requests"))

    return render_template(
        "request_form.html",
        categories=CATEGORIES,
        values=values,
        error=error,
        csrf_token=csrf_token(),
    ), (400 if error else 200)


@bp.get("/mine")
def my_requests():
    if g.user is None:
        return redirect(url_for("auth.login"))
    if not can_create_request(g.user["role"]):
        abort(403)
    return render_template("request_list.html", items=list_requests(g.user["id"]), manager=False)


@bp.get("/manage")
@manager_required
def manager_requests():
    return render_template("request_list.html", items=list_requests(g.user["id"]), manager=True)


@bp.get("/<int:request_id>")
def request_details(request_id):
    if g.user is None:
        return redirect(url_for("auth.login"))
    item = get_request_details(request_id, g.user["id"])
    if item is None:
        abort(404)
    return render_template(
        "request_details.html", item=item, manager=can_manage_requests(g.user["role"]),
        statuses=STATUSES, csrf_token=csrf_token(),
    )


@bp.post("/<int:request_id>/status")
@manager_required
def change_status(request_id):
    check_csrf()
    try:
        update_request_status(request_id, g.user["id"], request.form.get("status", ""))
    except PermissionError:
        abort(403)
    except ValueError as exc:
        abort(400, description=str(exc))
    except LookupError:
        abort(404)

    flash("Request status updated.")
    return redirect(url_for("maintenance.request_details", request_id=request_id))
