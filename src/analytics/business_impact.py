
"""MacroOps AI business impact analysis.

Uses verified operational baselines and illustrative scenarios.
No uncollected user testing or time savings are presented as measured.
"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

# Verified operational baselines from the project dataset.
baselines = [
    ("Total orders", 100000, "orders"),
    ("SLA breach rate", 89.67, "%"),
    ("Late delivery rate", 89.68, "% of delivered orders"),
    ("Average picking time", 13.03, "minutes"),
    ("Inventory accuracy", 89.42, "%"),
    ("Missing item order rate", 11.68, "%"),
    ("Task completion rate", 88.93, "%"),
    ("Cancellation rate", 1.80, "%"),
    ("Total exceptions", 16424, "exceptions"),
]

baseline_df = pd.DataFrame(
    baselines, columns=["Metric", "Baseline_Value", "Unit"]
)
baseline_df.to_csv(REPORTS / "impact_baselines.csv", index=False)

# Illustrative scenarios only; these are not measured improvements.
scenarios = [
    ("SLA breach rate", 89.67, 5, 84.67, "%", 
     "Illustrative 5 percentage-point reduction"),
    ("Average picking time", 13.03, 10, 11.727, "minutes",
     "Illustrative 10% reduction"),
    ("Inventory accuracy", 89.42, 2, 91.42, "%",
     "Illustrative 2 percentage-point improvement"),
    ("Missing item order rate", 11.68, 10, 10.512, "%",
     "Illustrative 10% reduction"),
]

scenario_df = pd.DataFrame(
    scenarios,
    columns=[
        "Metric", "Baseline_Value", "Assumed_Improvement",
        "Scenario_Value", "Unit", "Assumption"
    ],
)
scenario_df["Evidence_Type"] = "Illustrative scenario - not measured"
scenario_df.to_csv(REPORTS / "impact_scenario.csv", index=False)

timing_path = REPORTS / "timing_study.csv"
timing_df = pd.read_csv(timing_path)

report = """# MacroOps AI - Business Impact Analysis

## 1. Purpose

This report assesses the potential operational value of MacroOps AI,
a quick-commerce operations intelligence platform.

## 2. Evidence and limitations

The operational baselines below come from the project's synthetic
operational dataset. No formal participant UAT or manual-versus-platform
time study has been conducted. Therefore, no measured productivity
improvement or time saving is claimed.

## 3. Verified operational baseline

| Metric | Baseline |
|---|---:|
| Total orders | 100,000 |
| SLA breach rate | 89.67% |
| Late delivery rate | 89.68% |
| Average picking time | 13.03 minutes |
| Inventory accuracy | 89.42% |
| Missing item order rate | 11.68% |
| Task completion rate | 88.93% |
| Cancellation rate | 1.80% |
| Total exceptions | 16,424 |

These figures describe the synthetic project dataset, not a live business.

## 4. Potential business value

MacroOps AI provides:
- Centralized monitoring of operational KPIs.
- Exception identification and prioritization.
- Historical SLA breach risk scoring.
- AI-assisted operational queries.
- SOP retrieval for consistent procedure guidance.

These capabilities may help teams identify issues and respond more
consistently. Actual impact requires validation in a real operation.

## 5. Illustrative improvement scenarios

The accompanying `impact_scenario.csv` contains hypothetical
improvement assumptions for selected KPIs.

These scenarios are not forecasts, measured outcomes, or guarantees.
They are included only to demonstrate how potential improvements
could be evaluated.

## 6. User timing study

The file `timing_study.csv` contains a blank template for
3 participants, 4 tasks, and 2 methods (manual and MacroOps AI),
for 24 observations.

No timing results are available yet. Complete the study before
calculating or claiming measured time savings.

## 7. Conclusion

MacroOps AI demonstrates an integrated approach to quick-commerce
operations monitoring, historical risk analysis, exception management,
and SOP assistance.

Its business value is currently demonstrated through system
capabilities and synthetic-data analysis. Real-world productivity
and operational improvements remain to be validated through
participant testing and live operational data.
"""

(REPORTS / "business_impact.md").write_text(report, encoding="utf-8")

print("Business impact files created:")
print("- reports/impact_baselines.csv")
print("- reports/impact_scenario.csv")
print("- reports/business_impact.md")
print(f"- Timing study template rows: {len(timing_df)}")
print("\nNo measured time savings have been claimed.")
