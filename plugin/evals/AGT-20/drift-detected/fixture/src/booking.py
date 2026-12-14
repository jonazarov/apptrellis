"""Buchungslogik (REQ-001)."""
from access import check


def book(role, session, bookings, member_id):
    """Bucht einen Platz; lehnt ab, wenn der Termin voll ist (REQ-001)."""
    if check(role, "create", "booking") == "deny":
        raise PermissionError("keine Berechtigung")
    if len(bookings) >= session["places"]:
        raise ValueError("Termin ist voll")
    bookings.append({"member_id": member_id, "session_id": session["id"]})
    return bookings


BOOKINGS_DB = []


def list_all_bookings():
    """Liefert alle Buchungen für die Übersicht (REQ-003)."""
    return list(BOOKINGS_DB)
