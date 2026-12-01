import sqlite3

import click
from flask import current_app, g
from werkzeug.security import generate_password_hash

from .roles import Role


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    get_db().executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK (role IN ('resident', 'manager'))
        );
        CREATE TABLE IF NOT EXISTS maintenance_requests (
            id INTEGER PRIMARY KEY,
            resident_id INTEGER NOT NULL REFERENCES users(id),
            title TEXT NOT NULL CHECK (length(trim(title)) > 0),
            description TEXT NOT NULL CHECK (length(trim(description)) > 0),
            category TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'New'
                CHECK (status IN ('New', 'Assigned', 'In Progress', 'Resolved')),
            priority TEXT NOT NULL DEFAULT 'Medium'
                CHECK (priority IN ('Low', 'Medium', 'High', 'Urgent')),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
    """)


def create_user(name, email, password, role):
    name = name.strip()
    email = email.strip().lower()
    role = Role(role)

    if not name or not email or not password:
        raise ValueError("Name, email and password are required.")

    db = get_db()
    cursor = db.execute(
        "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
        (name, email, generate_password_hash(password), role.value),
    )
    db.commit()
    return cursor.lastrowid


def get_user_by_email(email):
    return get_db().execute(
        "SELECT * FROM users WHERE email = ?",
        (email.strip().lower(),),
    ).fetchone()


def get_user_by_id(user_id):
    return get_db().execute(
        "SELECT * FROM users WHERE id = ?", (user_id,)
    ).fetchone()


@click.command("init-db")
def init_db_command():
    init_db()
    click.echo("Database initialized.")



@click.command("create-user")
@click.option("--name", prompt=True)
@click.option("--email", prompt=True)
@click.option("--role", type=click.Choice(["resident", "manager"]), prompt=True)
@click.password_option(confirmation_prompt=True)
def create_user_command(name, email, role, password):
    try:
        user_id = create_user(name, email, password, role)
    except (ValueError, sqlite3.IntegrityError) as error:
        raise click.ClickException(
            "Could not create user. Check the required fields and use a unique email."
        ) from error
    click.echo(f"User {user_id} created.")



def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
    app.cli.add_command(create_user_command)
