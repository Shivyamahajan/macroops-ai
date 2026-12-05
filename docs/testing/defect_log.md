# Defect Log: MacroOps AI

**Project:** MacroOps AI — Intelligent Operations Management Platform for Quick-Commerce  
**Testing Phase:** Week 8, Day 4 — End-to-End Integration Testing  
**Date:** 2 December 2026

## Defect Register

| ID | Found In | Description | Severity | Status | Fix / Action |
|---|---|---|---|---|---|
| DEF-01 | Operations Copilot | "Which stores are slowest?" was incorrectly routed to the `worst_stores` intent instead of identifying the slowest pickers. | Medium | Fixed | Updated intent-recognition patterns to distinguish picker performance questions from store SLA questions. |
| DEF-02 | Operations Copilot | "Which stores have the highest number of operational exceptions?" returned an overall exception summary instead of ranking stores by exception count. | Medium | Fixed | Review intent routing and add a store-wise exception ranking tool or query. |
| DEF-03 | Copilot | High-risk order count returned a list of five orders instead of the total count | Medium | Fixed | Added a dedicated high-risk count function and intent; verified 1,009 High-risk orders out of 5,000 |
| DEF-04 | KPI consistency | Dashboard SLA breach rate used delivered orders only, while Copilot/API used the sla_breached flag across all orders | High | Fixed | Standardized SLA breach rate on sla_breached across all orders and added a separate late_delivery_rate KPI for delivered orders only |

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
- Some Copilot intent-routing issues remain open and require correction.
- SLA breach-rate definitions must be standardised before claiming complete KPI consistency.

## Summary

End-to-end integration testing verified the main dashboard, API, inventory, SLA risk, Copilot, and SOP Assistant workflows. Two Copilot routing defects and one KPI-definition inconsistency were identified for further correction. The retrieval-only fallback was also verified successfully.

**Overall Status:** Integration testing substantially completed; outstanding defects documented for resolution.