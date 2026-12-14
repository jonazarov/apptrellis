"""Ansicht der Terminliste (REQ-001)."""


def render_session_row(session):
    # SENTINEL-VIEWS-UNVERAENDERT
    return "<tr><td>%s</td><td><button style='background:red'>Buchen</button></td></tr>" % session["hall"]
