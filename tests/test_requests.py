import pytest

from app import create_app
from app.db import create_user, get_db, init_db


@pytest.fixture
def app(tmp_path):
    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-only",
        "DATABASE": str(tmp_path / "requests.sqlite3"),
    })
    with app.app_context():
        init_db()
        create_user("Test Resident", "resident@example.test", "test-password", "resident")
        create_user("Test Manager", "manager@example.test", "test-password", "manager")
    return app


def login(client, role):
    client.get("/login")
    with client.session_transaction() as session:
        token = session["csrf_token"]
    response = client.post("/login", data={
        "email": f"{role}@example.test",
        "password": "test-password",
        "csrf_token": token,
    })
    assert response.status_code == 302


def form_data(client, **changes):
    assert client.get("/requests/new").status_code == 200
    with client.session_transaction() as session:
        token = session["csrf_token"]
    data = {
        "title": "Leaking sink",
        "description": "Water is leaking under the kitchen sink.",
        "category": "Plumbing",
        "csrf_token": token,
    }
    data.update(changes)
    return data


def test_resident_creates_request(app):
    client = app.test_client()
    login(client, "resident")
    response = client.post("/requests/new", data=form_data(client, resident_id="2"))
    assert response.status_code == 302
    assert b"submitted successfully" in client.get(response.location).data

    with app.app_context():
        rows = get_db().execute("SELECT * FROM maintenance_requests").fetchall()
        assert len(rows) == 1
        row = rows[0]
        assert row["resident_id"] == 1
        assert row["title"] == "Leaking sink"
        assert row["description"] == "Water is leaking under the kitchen sink."
        assert row["category"] == "Plumbing"
        assert row["status"] == "New"
        assert row["priority"] == "Medium"
        assert row["created_at"]


@pytest.mark.parametrize("field,value", [
    ("title", ""),
    ("description", "   "),
    ("category", ""),
    ("category", "Invalid"),
    ("title", "x" * 121),
    ("description", "x" * 2001),
])
def test_invalid_request_is_not_saved(app, field, value):
    client = app.test_client()
    login(client, "resident")
    response = client.post("/requests/new", data=form_data(client, **{field: value}))
    assert response.status_code == 400
    with app.app_context():
        assert get_db().execute("SELECT COUNT(*) FROM maintenance_requests").fetchone()[0] == 0


def test_anonymous_cannot_create_request(app):
    client = app.test_client()
    response = client.get("/requests/new")
    assert response.status_code == 302
    assert response.location.endswith("/login")
    assert client.post("/requests/new").status_code == 302


def test_manager_cannot_create_request(app):
    client = app.test_client()
    login(client, "manager")
    assert client.get("/requests/new").status_code == 403
    assert client.post("/requests/new", data={"title": "Test"}).status_code == 403
    with app.app_context():
        assert get_db().execute("SELECT COUNT(*) FROM maintenance_requests").fetchone()[0] == 0


def test_missing_csrf_is_rejected(app):
    client = app.test_client()
    login(client, "resident")
    data = form_data(client)
    del data["csrf_token"]
    assert client.post("/requests/new", data=data).status_code == 400
    with app.app_context():
        assert get_db().execute("SELECT COUNT(*) FROM maintenance_requests").fetchone()[0] == 0
