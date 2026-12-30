# Order Tracker
A small Streamlit app to see document orders, spot problems and move orders between stages.

## Run
    pip install -r requirements.txt
    streamlit run app.py
    python -m pytest

## Choices I made
- Stage order: RECEIVED, DOCS_CHECKED, SUBMITTED, ISSUED, DELIVERED.
- A held order goes back to the stage it left.
- Possible duplicates (same email and service) are flagged, not deleted.
- Emails are compared ignoring capitals and spaces.
- The table lists the earliest deadline first.
- A hold needs a reason. Old holds without one are flagged.
- "As of date" is selectable because the sample data is dated around January 2027.
