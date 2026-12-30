import json
from datetime import date
from pathlib import Path

import streamlit as st

import rules

FILE = Path(__file__).parent / "orders.json"

with open(FILE) as f:
    orders = json.load(f)

st.title("Order Tracker")
today = str(st.date_input("As of date", date(2027, 1, 8)))
choice = st.selectbox("Show stage", ["ALL", "ON_HOLD"] + rules.STAGES)

rows = []
for o in orders:
    if choice in ("ALL", o["stage"]):
        rows.append({
            "Reference": o["reference"],
            "Customer": o["customerName"],
            "Service": o["service"],
            "Stage": o["stage"],
            "Needed by": o["neededBy"],
            "Warnings": ", ".join(rules.warnings(o, orders, today)),
        })
# Orders with the earliest deadline come first, no deadline goes last
rows.sort(key=lambda row: row["Needed by"] or "9999-12-31")
st.dataframe(rows, hide_index=True)

st.subheader("Update an order")
ref = st.selectbox("Order", [o["reference"] for o in orders])
order = next(o for o in orders if o["reference"] == ref)
st.write("Current stage:", order["stage"])
if order["holdReason"]:
    st.write("Hold reason:", order["holdReason"])


def save():
    with open(FILE, "w") as f:
        json.dump(orders, f, indent=2)
    st.rerun()


if order["stage"] == "ON_HOLD":
    if st.button("Resume"):
        rules.resume(order, today)
        save()
elif order["stage"] != "DELIVERED":
    if st.button("Move to " + rules.next_stage(order)):
        rules.move_forward(order, today)
        save()
    reason = st.text_input("Hold reason")
    if st.button("Put on hold"):
        try:
            rules.put_on_hold(order, reason, today)
            save()
        except ValueError as e:
            st.error(str(e))
