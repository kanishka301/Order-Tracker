import pytest

import rules


def make(stage="RECEIVED"):
    return {"reference": "A", "email": "a@x.com", "service": "APOSTILLE",
            "stage": stage, "stageSince": "2027-01-01", "neededBy": None,
            "heldFrom": None, "holdReason": None}


def test_move_forward():
    order = make()
    rules.move_forward(order, "2027-01-08")
    assert order["stage"] == "DOCS_CHECKED"


def test_delivered_cannot_move():
    with pytest.raises(ValueError):
        rules.move_forward(make("DELIVERED"), "2027-01-08")


def test_hold_needs_reason():
    with pytest.raises(ValueError):
        rules.put_on_hold(make(), "  ", "2027-01-08")


def test_resume_returns_to_old_stage():
    order = make("SUBMITTED")
    rules.put_on_hold(order, "Bad scan", "2027-01-08")
    rules.resume(order, "2027-01-09")
    assert order["stage"] == "SUBMITTED"
