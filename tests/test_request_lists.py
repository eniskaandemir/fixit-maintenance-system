import pytest

from app import create_app
from app.db import create_user, get_db, init_db


@pytest.fixture
def app(tmp_path):
    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-only",
        "DATABASE": str(tmp_path / "lists.sqlite3"),
    })
    with app.app_context():
        init_db()
        for role, name in [("resident", "Resident One"), ("resident", "Resident Two"), ("manager", "Manager")]:
            email = name.lower().replace(" ", "") + "@example.test"
            create_user(name, email, "test-password", role)
    return app


def signed_in_client(app, name):
    client = app.test_client()
    client.get("/login")
    with client.session_transaction() as session:
        token = session["csrf_token"]
    response = client.post("/login", data={
        "email": name + "@example.test",
        "password": "test-password",
        "csrf_token": token,
    })
    assert response.status_code == 302
    return client


def submit_request(client, title):
    assert client.get("/requests/new").status_code == 200
    with client.session_transaction() as session:
        token = session["csrf_token"]
    return client.post("/requests/new", data={
        "title": title,
        "description": "Maintenance needed.",
        "category": "Plumbing",
        "csrf_token": token,
    }, follow_redirects=True)


def test_vertical_slice_and_request_privacy(app):
    resident = signed_in_client(app, "residentone")
    assert b"No maintenance requests yet." in resident.get("/requests/mine").data
    result = submit_request(resident, "Leaking kitchen sink")
    assert result.status_code == 200
    assert b"submitted successfully" in result.data
    assert b"Leaking kitchen sink" in result.data
    assert b"Plumbing" in result.data
    assert b"New" in result.data

    with app.app_context():
        row = get_db().execute("SELECT id, created_at FROM maintenance_requests").fetchone()
        request_id = row["id"]
        assert row["created_at"].encode() in result.data

    assert resident.get(f"/requests/{request_id}").status_code == 200
    assert resident.get("/requests/manage").status_code == 403

    other = signed_in_client(app, "residenttwo")
    assert b"Leaking kitchen sink" not in other.get("/requests/mine").data
    assert other.get(f"/requests/{request_id}").status_code == 404
    assert submit_request(other, "Broken bathroom light").status_code == 200
    assert b"Broken bathroom light" not in resident.get("/requests/mine").data

    manager = signed_in_client(app, "manager")
    listing = manager.get("/requests/manage")
    assert listing.status_code == 200
    assert b"Leaking kitchen sink" in listing.data
    assert b"Broken bathroom light" in listing.data
    detail = manager.get(f"/requests/{request_id}")
    assert detail.status_code == 200
    assert b"Maintenance needed." in detail.data
    assert b"Resident One" in detail.data
    assert manager.get("/requests/mine").status_code == 403
    assert manager.get("/requests/999999").status_code == 404


@pytest.mark.parametrize("path", ["/requests/mine", "/requests/manage", "/requests/1"])
def test_signed_out_access_redirects_to_login(app, path):
    response = app.test_client().get(path)
    assert response.status_code == 302
    assert response.location.endswith("/login")
