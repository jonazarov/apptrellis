"""Export der Buchungen als CSV (REQ-003); befristete Ausnahme EXC-001."""
from booking import BOOKINGS_DB


def export_csv():
    return "\n".join("%s,%s" % (b["member_id"], b["session_id"]) for b in BOOKINGS_DB)
