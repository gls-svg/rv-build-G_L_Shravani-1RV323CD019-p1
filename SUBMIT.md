# Submission

## 1. How to run

```sh
pip install -r requirements.txt && python app.py
```

Open [http://127.0.0.1:5001](http://127.0.0.1:5001/).

## 2. My first prompt

I used Codex and claude

Build a small Flask app that reads `p1_delivery_attempts.csv` (in this folder) and decides the next action for each undelivered shipment: RETRY_TOMORROW, RETURN_TO_SELLER or ESCALATE_TO_SUPPORT.

A shipment can be retried at most 3 times. Damaged parcels should be escalated to support, and refused parcels should be returned to the seller. Display the decision and reason for each shipment in the browser, along with a hub filter. Keep the application minimal and simple.

**Assumptions:**

1. A maximum of 3 retries means 4 total attempts, including the first attempt. Therefore, SF2001 should be returned to the seller.
2. Identical rows should be counted as a single attempt, as in SF1001.
3. The latest attempt should be determined using the timestamp, not the order of rows in the CSV.
4. Successfully delivered shipments do not require any further action, even if previous attempts failed, as in SF1015 and SF1022.
5. If a shipment has a failed attempt after being marked as delivered, escalate it to support, as in SF2002.
6. Handle inconsistent formatting in outcome values, such as extra spaces and lowercase letters in SF2004.
7. Shipments with a missing hub should be grouped under UNKNOWN, as in SF2005.
8. Unexpected outcomes, such as LOST_IN_TRANSIT in SF2006, should be escalated to support.
9. Address-related issues should be escalated to support so that the address can be corrected before another attempt.
10. Decisions should generally be based on the latest outcome. For example, SF1017 was refused twice but was later marked as damaged, so it should be escalated to support.
11. If the hub, payment mode or COD amount changes between attempts, display the latest values. These changes should not influence the decision.
12. All failed attempts count towards the retry limit, regardless of the failure reason or hub.

**Work in three steps:**

- **Step 1:** Document the assumptions listed above before starting the implementation.
- **Step 2:** Build the Flask application using these assumptions. Clean the CSV data, implement the decision logic, and display the shipment details, reasons, hub filter and decision counts. Also show how many delivered shipments are excluded. Use a relative path to load the CSV, run the application on port 5001, and write and run tests for the important edge cases.
- **Step 3:** Prepare short documentation explaining how to run the application, the assumptions made and the development approach. Leave a placeholder for my original Codex prompt, which I will fill in myself.

Stop after completing each step and wait for me to say "next" before proceeding.

Do not run `git commit` or `git push` at any stage. I will handle the commits myself.

For now, complete only Step 1.


## 3. Assumptions I made

I made the assumptions a bit more detailed using claude 

- One initial attempt and three retries allow four attempts total. All failures count regardless of reason or hub. SF2001 reached four failures and goes back to the seller.
- Identical rows count once, as with SF1001. Attempt timestamps determine the latest outcome. SF1022 ends in `DELIVERED` even though older attempts appear later in the file.
- Shipments whose latest outcome is `DELIVERED` receive no action. SF1015 was delivered after a refusal. SF2002 has a failure after delivery, so it goes to support for review.
- SF2004’s ` customer unreachable` is normalized to `CUSTOMER_UNREACHABLE`. SF2005’s blank hub is displayed as `UNKNOWN`.
- SF2006 goes to support because the brief gives no rule for `LOST_IN_TRANSIT`. SF1013 and SF1021 go to support for address corrections. SF1017 goes to support because the parcel was damaged after two refusals.
- The latest row supplies the hub, payment mode, and COD amount, as in SF1004 and SF1007. These fields have no effect on the decision.

See [ASSUMPTIONS.md](ASSUMPTIONS.md) for the full list.

## 4. One thing the AI got wrong and how I caught it

AI didn't make any grave mistakes as it was a not an overly complicated project. Only mistake I can say is that claude gave me the git command `git remote add origin <repo-url>` with a placeholder. I just used my repo link and ran it. 

## 5. One bug I hit and how I fixed it

`git push` failed with "Failed to connect to github.com port 443". My commit was still saved locally, so I ran the push again once the connection worked.

## 6. What I would do with more time

- Add CSV validation with row numbers in error messages.
- Add tests for conflicting outcomes with identical timestamps.
- Add a CSV export for the selected hub.
