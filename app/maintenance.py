from .db import get_db, get_user_by_id
from .roles import can_create_request, can_manage_requests, can_view_request


CATEGORIES = (
    "Plumbing",
    "Electrical",
    "Heating",
    "Appliances",
    "Internet",
    "Doors and Locks",
    "Other",
)


def create_maintenance_request(resident_id, title, description, category):
    title = title.strip()
    description = description.strip()
    category = category.strip()

    if not title or not description or not category:
        raise ValueError("Title, description and category are required.")

    if category not in CATEGORIES:
        raise ValueError("Choose a valid category.")

    if len(title) > 120 or len(description) > 2000:
        raise ValueError("Use a title of up to 120 characters and a description of up to 2000 characters.")

    resident = get_user_by_id(resident_id)
    if resident is None or not can_create_request(resident["role"]):
        raise PermissionError("Only residents can create maintenance requests.")

    db = get_db()
    cursor = db.execute(
        """
        INSERT INTO maintenance_requests (resident_id, title, description, category)
        VALUES (?, ?, ?, ?)
        """,
        (resident_id, title, description, category),
    )
    db.commit()
    return cursor.lastrowid


def list_requests(user_id):
    user = get_user_by_id(user_id)
    if user is None:
        raise PermissionError("Sign in first.")
    db = get_db()
    query = """
        SELECT r.*, u.name AS resident_name
        FROM maintenance_requests r JOIN users u ON u.id = r.resident_id
    """
    if can_manage_requests(user["role"]):
        return db.execute(query + " ORDER BY r.created_at DESC, r.id DESC").fetchall()
    if can_create_request(user["role"]):
        return db.execute(
            query + " WHERE r.resident_id = ? ORDER BY r.created_at DESC, r.id DESC",
            (user_id,),
        ).fetchall()
    raise PermissionError("Invalid user role.")


def get_request_details(request_id, user_id):
    user = get_user_by_id(user_id)
    if user is None:
        return None
    row = get_db().execute(
        """
        SELECT r.*, u.name AS resident_name
        FROM maintenance_requests r JOIN users u ON u.id = r.resident_id
        WHERE r.id = ?
        """,
        (request_id,),
    ).fetchone()
    if row is None or not can_view_request(user["role"], user_id, row["resident_id"]):
        return None
    return row


STATUSES = ("New", "Assigned", "In Progress", "Resolved")


def update_request_status(request_id, manager_id, status):
    user = get_user_by_id(manager_id)
    if user is None or not can_manage_requests(user["role"]):
        raise PermissionError("Only managers can update request status.")
    if status not in STATUSES:
        raise ValueError("Choose a valid status.")

    db = get_db()
    result = db.execute(
        """
        UPDATE maintenance_requests
        SET status = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
        """,
        (status, request_id),
    )
    if result.rowcount == 0:
        raise LookupError("Maintenance request not found.")
    db.commit()
