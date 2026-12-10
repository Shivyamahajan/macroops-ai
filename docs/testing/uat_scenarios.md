# UAT Scenarios: MacroOps AI

## 1. Purpose

User Acceptance Testing (UAT) is conducted to evaluate whether users can complete practical operational tasks using the MacroOps AI platform.

The testing covers four business scenarios involving inventory discrepancies, SLA risk monitoring, slow-picking exceptions, and store-level SLA performance.

## 2. UAT Scenarios

| ID | Persona | Scenario | Expected Behaviour |
|---|---|---|---|
| UAT-01 | Frontline Picker | Asks: "What is the procedure for an inventory discrepancy above 10 units?" | Retrieves SOP-INV-001, provides accurate steps, identifies escalation requirements, and displays the source |
| UAT-02 | Operations Manager | Asks: "Which orders are at risk of missing SLA?" | Returns a list of orders with risk scores and clearly identifies demonstration mode |
| UAT-03 | Fulfillment Manager | Investigates a slow-pick exception, opens it, reviews the recommended action, and asks Copilot about slow pickers | Finds the exception, displays the recommended action, and Copilot returns slowest pickers matching the available data |
| UAT-04 | Operations Manager | Asks: "What is our SLA breach rate for ST044?" | Returns an SLA breach figure matching the underlying dataset |

## 3. Testing Participants

Potential participants:
- Classmates or friends acting as business-role personas.
- Project developer conducting preparation and recording.

Actual participants and their roles will be recorded in the UAT results document.

## 4. Testing Environment

- Application: MacroOps AI
- Environment: Local Streamlit application
- Dataset: Synthetic operational dataset
- AI components: GenAI Copilot and SOP Assistant

## 5. Acceptance Criteria

A scenario is considered:
- Pass: Expected behaviour is achieved.
- Partial: The task is completed with some missing or incorrect behaviour.
- Fail: The expected task cannot be completed.

All partial and failed scenarios will be reviewed for defects, fixes, and retesting.
