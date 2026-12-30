"""Aggregate overview; no notification or sprint-planning features yet."""
from app.repositories import guests, rsvps, vendors, budget, seating, events

def overview():
    guest_rows = guests.repository.list()
    rsvp_rows = rsvps.repository.list()
    totals = {status: sum(row["status"] == status for row in rsvp_rows)
              for status in ("accepted", "declined")}
    totals["pending"] = len(guest_rows) - totals["accepted"] - totals["declined"]
    budget_rows = budget.repository.list()
    planned = sum(row["planned"] for row in budget_rows)
    actual = sum(row["actual"] for row in budget_rows)
    return {
        "guest_count": len(guest_rows), "rsvp": totals,
        "budget": {"planned": planned, "actual": actual, "remaining": planned - actual},
        "vendors_booked": sum(row["status"] == "booked" for row in vendors.repository.list()),
        "seated": len(seating.repository.list()),
        "upcoming_events": sorted([e for e in events.repository.list() if e["status"] == "planned"],
                                  key=lambda e: (e["event_date"], e["event_time"])),
    }
