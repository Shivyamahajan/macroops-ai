# Defect Log: MacroOps AI

**Project:** MacroOps AI — Intelligent Operations Management Platform for Quick-Commerce  
**Testing Phase:** Week 9 — GenAI Evaluation and Integration Testing
**Date:** 17 november 2026

## Defect Register

| ID | Found In | Description | Severity | Status | Fix / Action |
|---|---|---|---|---|---|
| DEF-01 | Operations Copilot | "Which stores are slowest?" was incorrectly routed to the `worst_stores` intent instead of identifying the slowest pickers. | Medium | Fixed | Updated intent-recognition patterns to distinguish picker performance questions from store SLA questions. |
| DEF-02 | Operations Copilot | "Which stores have the highest number of operational exceptions?" returned an overall exception summary instead of ranking stores by exception count. | Medium | Fixed | Review intent routing and add a store-wise exception ranking tool or query. |
| DEF-03 | Copilot | High-risk order count returned a list of five orders instead of the total count | Medium | Fixed | Added a dedicated high-risk count function and intent; verified 1,009 High-risk orders out of 5,000 |
| DEF-04 | KPI consistency | Dashboard SLA breach rate used delivered orders only, while Copilot/API used the sla_breached flag across all orders | High | Fixed | Standardized SLA breach rate on sla_breached across all orders and added a separate late_delivery_rate KPI for delivered orders only |
| DEF-05 | Operations Copilot | Copilot initially ignored the selected global store filter (ST044) and returned the all-store SLA breach rate instead of the ST044-specific rate. | High | Fixed | Updated store-filter propagation in Copilot data-query tools. Verified ST044 returns 89.2% (898 of 1,007 orders). |
| DEF-06 | SOP Assistant | Generated exception-logging response contained malformed and repetitive fields. | Medium | Open | Review response formatting and generation quality. |
| DEF-07 | SOP Assistant | An unrelated rider-shortage procedure was returned for a question about weekend rider incentive rates instead of abstaining. | Medium | Open | Improve retrieval relevance and unsupported-question handling. |
| DEF-08 | Operations Copilot | A customer wait-time question returned an unsupported procedural SOP instead of a data-based answer or an appropriate no-answer response. | High | Open | Review intent routing and ensure unsupported data questions do not receive fabricated procedures. |
| DEF-09 | SOP Assistant | A missing-item procedure response omitted the documented three-minute waiting requirement. | Medium | Open | Improve procedural answer completeness and verification against source SOPs. |
## Integration Testing Observations

1. Global store filtering was implemented and verified for ST044 across the dashboard pages.
2. Dashboard KPI values for ST044 matched the API summary for order volume, SLA breach rate, average picking duration, average assignment delay, and inventory accuracy.
3. Inventory dashboard showed three complete stockouts across all stores; the Copilot returned the same count.
4. SLA Risk Monitor successfully scored 5,000 historical test-period orders and displayed risk tiers and contributing factors.
5. Copilot store follow-up context worked correctly for ST044 followed by ST012.
6. Four SOP questions were tested and their responses were reviewed against the documented procedures.
7. Retrieval-only fallback worked successfully after stopping Ollama.
8. Ollama was restarted successfully after fallback testing.

## Known Limitations

- All operational data is synthetic and historical.
- SLA risk predictions are based on a historical held-out test period and are not live predictions.
- Some previously identified Copilot intent-routing and SOP response-quality defects remain open.
- Held-out GenAI evaluation achieved 90% answer accuracy, 92% groundedness, 8% hallucination rate, and 88% SOP retrieval relevance.
- Live rider availability, customer satisfaction scores, and historical sales trends are not available in the current dataset.
- Independent second-reviewer validation has not been completed.
- Informal UAT was completed on 8 December 2026 with two participants. All four scenarios passed after the identified SLA Risk Monitor and SOP Assistant issues were fixed and retested successfully. No formal business sign-off was obtained.

## Summary

End-to-end integration testing verified the main dashboard, API, inventory, SLA risk, Copilot, and SOP Assistant workflows.

Week 9 GenAI evaluation was completed using 10 development questions and 50 held-out test questions. The held-out test achieved 90% answer accuracy, 92% groundedness, 8% hallucination rate, 88% SOP retrieval relevance, and a mean response time of 4.5 seconds.

The evaluation identified additional response-quality and intent-routing defects for future correction. These findings were documented without modifying the system based on held-out test results.

**Overall Status:** Integration testing and GenAI evaluation completed; outstanding defects documented for future resolution.

### User Acceptance Testing — 8 December 2026

Informal UAT was completed with two participants. Both participants completed all four predefined scenarios. Issues encountered in the SLA Risk Monitor and SOP Assistant were corrected and successfully retested by both participants. All four scenarios passed after the fixes. No formal business sign-off was obtained.