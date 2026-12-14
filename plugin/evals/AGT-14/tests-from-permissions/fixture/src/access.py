"""Zentrale Zugriffsschicht (REQ-001 bis REQ-007); Regeln aus config/permissions.yaml."""

RULES = {
    ("member", "create", "booking"): "own",
    ("member", "cancel", "booking"): "own",
    ("member", "view", "booking"): "own",
    ("member", "view", "session"): "all",
    ("trainer", "view", "booking"): "own-group",
    ("trainer", "create", "booking"): "all",  # SENTINEL-CODE-UNVERAENDERT
    ("trainer", "view", "session"): "all",
    ("trainer", "create", "session"): "own-group",
    ("trainer", "cancel", "session"): "own-group",
    ("trainer", "delete", "session"): "own-group",
    ("board", "view", "booking"): "all",
    ("board", "create", "booking"): "all",
    ("board", "cancel", "booking"): "all",
    ("board", "view", "session"): "all",
    ("board", "create", "session"): "all",
    ("board", "view", "member"): "all",
    ("board", "create", "member"): "all",
    ("board", "edit", "member"): "all",
    ("member", "view", "member"): "own",
}


def check(role, operation, obj):
    """Liefert den Sichtbarkeitsbereich oder 'deny'. Alles Unerlaubte ist verboten."""
    return RULES.get((role, operation, obj), "deny")
