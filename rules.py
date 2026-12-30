# Order rules. These are ASSUMED: check them against the assignment.
STAGES = ["RECEIVED", "DOCS_CHECKED", "SUBMITTED", "ISSUED", "DELIVERED"]


def next_stage(order):
    """Return the stage after the current one, or None."""
    stage = order["stage"]
    if stage in ("ON_HOLD", "DELIVERED"):
        return None
    return STAGES[STAGES.index(stage) + 1]


def move_forward(order, today):
    new = next_stage(order)
    if new is None:
        raise ValueError("This order cannot move forward")
    order["stage"] = new
    order["stageSince"] = today


def put_on_hold(order, reason, today):
    if order["stage"] in ("ON_HOLD", "DELIVERED"):
        raise ValueError("This order cannot be put on hold")
    if not reason.strip():
        raise ValueError("Please give a reason")
    order["heldFrom"] = order["stage"]
    order["holdReason"] = reason.strip()
    order["stage"] = "ON_HOLD"
    order["stageSince"] = today


def resume(order, today):
    if order["stage"] != "ON_HOLD":
        raise ValueError("This order is not on hold")
    order["stage"] = order["heldFrom"]
    order["heldFrom"] = None
    order["holdReason"] = None
    order["stageSince"] = today


def warnings(order, all_orders, today):
    """Problems a staff member should look at. Dates are YYYY-MM-DD text."""
    found = []
    needed = order["neededBy"]
    if needed and needed < today and order["stage"] != "DELIVERED":
        found.append("Overdue")
    if order["stage"] == "ON_HOLD" and not order["holdReason"]:
        found.append("No hold reason")
    email = order["email"].strip().lower()
    for other in all_orders:
        if (other["reference"] != order["reference"]
                and other["email"].strip().lower() == email
                and other["service"] == order["service"]):
            found.append("Possible duplicate of " + other["reference"])
    return found
