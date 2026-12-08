# Week 9 - SOP Retrieval Test Results

Date: 6 December 2026

| Test Question | Expected SOP / Behaviour | Result |
|---|---|---|
| Inventory discrepancy above 10 units | sop_inventory_discrepancy.txt | PASS |
| Product with cracked seal | sop_damaged_items.txt | PASS |
| Delivery riders unavailable | sop_rider_delay_shortage.txt | PASS |
| Unrelated pizza question | No-match response | PASS |

No-match threshold: 0.60
Pizza query best retrieval distance: 0.6272
Actual response: No matching procedure found in the SOPs.
Mode: no_match
Sources returned: 0
Latency: 217.05 ms

Note: Relevant queries returned their expected SOP as the top retrieval result. The unrelated query was correctly rejected by the assistant.
