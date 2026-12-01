import pytest
from werkzeug.security import check_password_hash

from app import create_app
from app.db import create_user, get_user_by_email, init_db
from app.roles import can_create_request, can_manage_requests, can_view_request


@pytest.fixture
def app(tmp_path):
    app = create_app({"TESTING": True, "SECRET_KEY": "test-only", "DATABASE": str(tmp_path / "test.sqlite3")})
    with app.app_context():
        init_db()
        create_user("Test Resident", "resident@example.test", "test-password", "resident")
        create_user("Test Manager", "manager@example.test", "test-password", "manager")
    return app


def login(client, email, password="test-password"):
    client.get("/login")
    with client.session_transaction() as session:
        token = session["csrf_token"]
    return client.post("/login", data={"email": email, "password": password, "csrf_token": token})


@pytest.mark.parametrize("role", ["resident", "manager"])
def test_login_and_logout(app, role):
    client = app.test_client()
    assert login(client, f"{role}@example.test").status_code == 302
    account = client.get("/account")
    assert account.status_code == 200
    assert f"Role: {role}".encode() in account.data
    with client.session_transaction() as session:
        token = session["csrf_token"]
    assert client.post("/logout", data={"csrf_token": token}).status_code == 302
    assert client.get("/account").status_code == 302


def test_invalid_password(app):
    client = app.test_client()
    assert login(client, "resident@example.test", "incorrect").status_code == 401
    assert client.get("/account").status_code == 302


def test_missing_csrf(app):
    assert app.test_client().post("/login", data={"email": "resident@example.test"}).status_code == 400


def test_password_storage(app):
    with app.app_context():
        user = get_user_by_email("resident@example.test")
        assert user["password_hash"] != "test-password"
        assert check_password_hash(user["password_hash"], "test-password")


def test_role_permissions():
    assert can_create_request("resident")
    assert not can_create_request("manager")
    assert can_manage_requests("manager")
    assert not can_manage_requests("resident")
    assert can_view_request("resident", 1, 1)
    assert not can_view_request("resident", 1, 2)
    assert can_view_request("manager", 3, 2)
    assert not can_view_request(None, None, 2)
