# Submission

## 1. How to run

```sh
pip install -r requirements.txt && python app.py
```

Open [http://127.0.0.1:5001](http://127.0.0.1:5001/).

## 2. My first prompt

I used Codex.

> [Paste the exact first prompt here.]

## 3. Assumptions I made

- One initial attempt and three retries allow four attempts total. All failures count regardless of reason or hub. SF2001 reached four failures and goes back to the seller.
- Identical rows count once, as with SF1001. Attempt timestamps determine the latest outcome. SF1022 ends in `DELIVERED` even though older attempts appear later in the file.
- Shipments whose latest outcome is `DELIVERED` receive no action. SF1015 was delivered after a refusal. SF2002 has a failure after delivery, so it goes to support for review.
- SF2004’s ` customer unreachable` is normalized to `CUSTOMER_UNREACHABLE`. SF2005’s blank hub is displayed as `UNKNOWN`.
- SF2006 goes to support because the brief gives no rule for `LOST_IN_TRANSIT`. SF1013 and SF1021 go to support for address corrections. SF1017 goes to support because the parcel was damaged after two refusals.
- The latest row supplies the hub, payment mode, and COD amount, as in SF1004 and SF1007. These fields have no effect on the decision.

See [ASSUMPTIONS.md](ASSUMPTIONS.md) for the full list.

## 4. One thing the AI got wrong and how I caught it

TODO

## 5. One bug I hit and how I fixed it

TODO

## 6. What I would do with more time

- Add CSV validation with row numbers in error messages.
- Add tests for conflicting outcomes with identical timestamps.
- Add a CSV export for the selected hub.
