import pytest

from app import create_app
from app.db import create_user, get_db, init_db
from app.maintenance import create_maintenance_request


@pytest.fixture
def app(tmp_path):
    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-only",
        "DATABASE": str(tmp_path / "status.sqlite3"),
    })
    with app.app_context():
        init_db()
        resident_id = create_user("Test Resident", "resident@example.test", "test-password", "resident")
        create_user("Test Manager", "manager@example.test", "test-password", "manager")
        create_maintenance_request(resident_id, "Leaking sink", "Water is leaking.", "Plumbing")
    return app


def signed_in_client(app, role):
    client = app.test_client()
    client.get("/login")
    with client.session_transaction() as session:
        token = session["csrf_token"]
    response = client.post("/login", data={
        "email": f"{role}@example.test",
        "password": "test-password",
        "csrf_token": token,
    })
    assert response.status_code == 302
    assert client.get("/account").status_code == 200
    return client


def update_status(client, status, request_id=1, include_csrf=True):
    data = {"status": status}
    if include_csrf:
        with client.session_transaction() as session:
            data["csrf_token"] = session["csrf_token"]
    return client.post(f"/requests/{request_id}/status", data=data)


def stored_status(app):
    with app.app_context():
        return get_db().execute(
            "SELECT status FROM maintenance_requests WHERE id = 1"
        ).fetchone()["status"]


@pytest.mark.parametrize("status", ["New", "Assigned", "In Progress", "Resolved"])
def test_manager_updates_status(app, status):
    manager = signed_in_client(app, "manager")
    assert update_status(manager, status).status_code == 302
    assert stored_status(app) == status

    resident = signed_in_client(app, "resident")
    page = resident.get("/requests/1")
    assert page.status_code == 200
    assert f"<dt>Status</dt><dd>{status}</dd>".encode() in page.data


@pytest.mark.parametrize("status", ["", "Deleted", "resolved"])
def test_invalid_status_is_rejected(app, status):
    manager = signed_in_client(app, "manager")
    assert update_status(manager, status).status_code == 400
    assert stored_status(app) == "New"


def test_resident_cannot_update_status(app):
    resident = signed_in_client(app, "resident")
    assert update_status(resident, "Resolved").status_code == 403
    assert stored_status(app) == "New"


def test_anonymous_cannot_update_status(app):
    response = update_status(app.test_client(), "Resolved", include_csrf=False)
    assert response.status_code == 302
    assert response.location.endswith("/login")
    assert stored_status(app) == "New"


def test_missing_csrf_is_rejected(app):
    manager = signed_in_client(app, "manager")
    assert update_status(manager, "Resolved", include_csrf=False).status_code == 400
    assert stored_status(app) == "New"


def test_missing_request_returns_404(app):
    manager = signed_in_client(app, "manager")
    assert update_status(manager, "Resolved", request_id=999999).status_code == 404
    assert stored_status(app) == "New"


def test_status_form_is_manager_only(app):
    manager = signed_in_client(app, "manager")
    resident = signed_in_client(app, "resident")
    assert b'name="status"' in manager.get("/requests/1").data
    assert b'name="status"' not in resident.get("/requests/1").data
