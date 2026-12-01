from .db import get_db, get_user_by_id
from .roles import can_create_request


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
