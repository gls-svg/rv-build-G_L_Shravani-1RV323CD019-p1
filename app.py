import csv
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template, request


app = Flask(__name__)
CSV_PATH = Path(__file__).with_name("p1_delivery_attempts.csv")

RETRY = "RETRY_TOMORROW"
RETURN = "RETURN_TO_SELLER"
ESCALATE = "ESCALATE_TO_SUPPORT"
DECISIONS = (RETRY, RETURN, ESCALATE)
ATTEMPT_LIMIT = 4


def decide(outcome, failed_attempts, attempts):
    if outcome == "DELIVERED":
        return None, "Latest attempt was delivered."
    if failed_attempts < attempts:
        return ESCALATE, "A failed attempt follows a recorded delivery. Verify the shipment status."
    if outcome == "DAMAGED":
        return ESCALATE, "The parcel was reported damaged."
    if outcome == "REFUSED":
        return RETURN, "The customer refused the parcel."
    if outcome == "ADDRESS_ISSUE":
        return ESCALATE, "Correct the delivery address before another attempt."
    if outcome == "CUSTOMER_UNREACHABLE":
        if failed_attempts >= ATTEMPT_LIMIT:
            return RETURN, "The customer was unreachable and the four-attempt limit was reached."
        return RETRY, "The customer was unreachable and attempts remain."
    return ESCALATE, f"No delivery rule covers the outcome {outcome or '(blank)'}."


def shipment_decisions(path=CSV_PATH):
    attempts_by_shipment = defaultdict(list)
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as csv_file:
        for raw_row in csv.DictReader(csv_file):
            row_key = tuple(raw_row.values())
            if row_key in seen:
                continue
            seen.add(row_key)

            row = {field: value.strip() for field, value in raw_row.items()}
            row["attempted_at"] = datetime.fromisoformat(row["attempted_at"])
            row["outcome"] = "_".join(row["outcome"].upper().split())
            row["hub"] = row["hub"] or "UNKNOWN"
            attempts_by_shipment[row["shipment_id"]].append(row)

    shipments = []
    for shipment_id in sorted(attempts_by_shipment):
        history = attempts_by_shipment[shipment_id]
        history.sort(key=lambda row: row["attempted_at"])
        latest = history[-1]
        attempts = len(history)
        failed_attempts = sum(row["outcome"] != "DELIVERED" for row in history)
        decision, reason = decide(latest["outcome"], failed_attempts, attempts)
        shipments.append({
            **latest,
            "attempts": attempts,
            "decision": decision,
            "reason": f"{reason} Failed attempts: {failed_attempts} of {attempts} total.",
        })
    return shipments


@app.get("/")
def index():
    shipments = shipment_decisions()
    hubs = sorted({shipment["hub"] for shipment in shipments})
    selected_hub = request.args.get("hub", "")
    if selected_hub in hubs:
        shipments = [shipment for shipment in shipments if shipment["hub"] == selected_hub]
    else:
        selected_hub = ""

    counts = Counter(shipment["decision"] for shipment in shipments)
    return render_template(
        "index.html",
        shipments=[shipment for shipment in shipments if shipment["decision"]],
        hubs=hubs,
        selected_hub=selected_hub,
        decision_counts={decision: counts[decision] for decision in DECISIONS},
        delivered_count=counts[None],
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
