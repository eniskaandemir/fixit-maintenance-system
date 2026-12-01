from enum import StrEnum


class Role(StrEnum):
    RESIDENT = "resident"
    MANAGER = "manager"


def can_create_request(role: str | None) -> bool:
    return role == Role.RESIDENT


def can_manage_requests(role: str | None) -> bool:
    return role == Role.MANAGER


def can_view_request(role: str | None, user_id: int | None, resident_id: int) -> bool:
    if user_id is None:
        return False

    if can_manage_requests(role):
        return True

    return role == Role.RESIDENT and user_id == resident_id
