# Delivery decision assumptions

I made the assumptions a bit more detailed using claude

1. “Retried at most 3 times” permits one first attempt and three retries, for four attempts total. SF2001 has four failed attempts, so its decision is `RETURN_TO_SELLER`.
2. SF1001 has two identical rows. Together they count as one attempt.
3. Use `attempted_at` to identify the latest attempt regardless of CSV row order. SF1022 ends in `DELIVERED`.
4. Shipments whose latest outcome is `DELIVERED` get no action. SF1015 was delivered after an earlier `REFUSED` outcome.
5. SF2002 has a `CUSTOMER_UNREACHABLE` outcome one day after `DELIVERED`. The contradictory history warrants `ESCALATE_TO_SUPPORT`.
6. Normalize SF2004’s ` customer unreachable` outcome to `CUSTOMER_UNREACHABLE`.
7. Keep SF2005 in the results and show its blank hub as `UNKNOWN`.
8. The brief gives no rule for SF2006’s `LOST_IN_TRANSIT` outcome, so its decision is `ESCALATE_TO_SUPPORT`.
9. Use `ESCALATE_TO_SUPPORT` for `ADDRESS_ISSUE` so support can correct the address before another attempt. This applies to SF1013 and SF1021.
10. SF1017 was `REFUSED` twice and then marked `DAMAGED`. Its latest outcome determines the decision, `ESCALATE_TO_SUPPORT`.
11. Display the hub, payment mode, and COD amount from the latest row when those values change between attempts, as in SF1004 and SF1007. These fields have no effect on the decision.
12. All failed attempts count toward the limit, regardless of reason or hub.
