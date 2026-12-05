# Progress Log — MacroOps AI

**Author:** Shivya

This log records daily progress throughout the project.
Updated every working day.

---

## Month 1 — September 2026

### Week 1 (Sep 14–19) — Business Foundation

**Sep 14:**

* Created GitHub repository `macroops-ai`
* Set up the complete project folder structure
* Copied dummy operational datasets to `data/dummy/`
* Wrote the initial `README.md`
* Started industry research on quick-commerce operations

**Sep 15:**

* Completed industry research document
* Created AS-IS process map using an 8-lane swimlane structure
* Exported the process diagram to `reports/figures/`

**Sep 16:**

* Ran the pain point analysis Python script
* Identified key operational metrics including 89.7% SLA breach rate, 13.03-minute average picking duration, and 8.17-minute average rider assignment delay
* Wrote the complete pain point analysis document using verified dataset results

**Sep 17:**

* Wrote the business problem statement
* Defined the business problem, scope boundaries, and success metrics

**Sep 18:**

* Wrote the stakeholder map
* Created four representative user personas: Rahul, Priya, Arjun, and Amit

**Sep 19:**

* Reviewed all Week 1 documents for completeness
* Pushed Week 1 work to GitHub
* Updated Overleaf with the Business Context and Problem Analysis section

---

### Week 2 (Sep 21–26) — Product Strategy

**Sep 21:**

* Created four representative future-state user journey maps
* Identified expected user needs, workflow improvements, and product opportunities for each persona

**Sep 22:**

* Wrote the Product Vision document
* Defined five core product principles
* Defined target success outcomes for the three-month project

**Sep 23:**

* Wrote PRD Part 1
* Defined 12 user stories with acceptance criteria
* Defined functional requirements FR-001 to FR-022 and non-functional requirements

**Sep 24:**

* Wrote PRD Part 2
* Defined MVP scope, technical requirements, data requirements, assumptions, constraints, and out-of-scope items

**Sep 25:**

* Created the complete product backlog
* Defined 52 backlog items across 9 epics
* Classified backlog items by priority

**Sep 26:**

* Completed the Week 2 documentation review
* Verified user stories, functional requirements, MVP scope, and backlog
* Pushed Week 2 documentation to GitHub
* Updated README with Week 2 completion status
* Updated Overleaf with the Product Design and Requirements section

---

### Week 3 (Sep 28–Oct 1) — Project Planning

**Sep 28:**

* Created the three-month project plan and timeline
* Documented task dependencies, weekly development activities, progress reviews, risks, and key milestones
* Reviewed and aligned the project schedule with the product backlog

**Sep 29:**

* Created the running project progress log
* Began setting up the Agile project management structure using GitHub Projects

**Sep 30:**

- Completed the Agile project management board setup in GitHub Projects.
- Configured the five-column workflow: Backlog, This Week, In Progress, In Review, and Done.
- Created and configured project-specific Epic and Priority labels.
- Added all 52 product backlog items (B-001 to B-052) to the GitHub Project board.
- Verified that all 52 backlog items were visible and organized in the Backlog column.

**Oct 1:**

- Reviewed the project backlog and prepared for the upcoming data foundation and exploratory data analysis work.

---

## Month 2 — October 2026

### Week 4 (Oct 5–9) — Data Foundation and Exploratory Analysis

**Oct 5:**

* Loaded and inspected the five synthetic operational datasets: orders, picking, delivery, inventory, and workforce
* Confirmed 200,000 source records across the five datasets
* Ran the data quality report; all five source tables reported zero missing values and zero duplicate rows under the implemented checks

**Oct 6:**

* Created the integrated master operational dataset at `data/processed/master_operational_all_tables.csv`
* Preserved 100,000 unique orders in the master dataset, with 49 columns
* Documented unmatched picking and delivery records resulting in missing joined features
* Implemented and ran the operational KPI calculator

**Oct 7:**

* Completed EDA Notebook Part 1 (Cells 1–6)
* Generated visualizations for order status, hourly SLA performance, store performance, picking, and delivery

**Oct 8:**

* Completed EDA Notebook Part 2 (Cells 7–12)
* Analyzed inventory accuracy, store-level inventory performance, and workforce workload
* Generated a feature correlation matrix and operational exception summary
* Completed the EDA summary and verified that all 10 EDA figure files exist

**Oct 9:**

* Verified the data loading, data quality, master dataset, and KPI calculator scripts
* Completed and saved all 10 EDA visualizations
* Committed the EDA notebook, progress log, and analysis figures to   GitHub (commit 4546d25)
* Pushed the changes successfully to the main branch
* Updated the GitHub Projects board: moved B-001 to B-006 to Done and B-028, B-030, B-031, and B-034 to This Week

### Week 5 (Oct 12–16) — Operations Dashboard Development

**Oct 12:**

* Reviewed the integrated operational datasets and existing KPI calculations.
* Reviewed the Operations Overview dashboard requirements and layout.
* Planned the presentation of key operational metrics and performance visualizations.

**Oct 13:**

* Developed and refined the Exception Management dashboard.
* Integrated exception detection results into the dashboard.
* Added exception severity summaries, filtering options, and exception details.
* Implemented CSV export functionality for exception records.

**Oct 14:**

* Developed the Inventory Status dashboard.
* Added inventory accuracy, stockout, negative variance, and high variance KPIs.
* Added inventory analysis visualizations and store-level health information.
* Implemented an adjustable inventory accuracy threshold.

**Oct 15:**

* Integrated the Operations Overview, Exception Management, and Inventory Status pages into the Streamlit application.
* Configured sidebar navigation between the three dashboard pages.
* Tested dashboard functionality and reviewed KPI displays, charts, filters, and tables.
* Fixed navigation and application issues identified during testing.

**Oct 16:**

* Reviewed all three dashboard pages: Operations Overview, Exception Management, and Inventory Status.
* Reviewed the Week 5 implementation and prepared documentation updates.
* Prepared the completed dashboard work for GitHub synchronization and project board updates.

### **Oct 19 — Day 1: Feature Engineering**

* Inspected the master operational dataset containing 100,000 records and 22 columns.
* Identified and reviewed relevant features for SLA breach prediction.
* Implemented the feature engineering pipeline in `src/ai/feature_engineering.py`.
* Created 11 model-ready features, including order details, SLA window, picking metrics, and delivery metrics.
* Excluded outcome-related columns to reduce target leakage.
* Prepared a time-based training, validation, and test split.
* Generated an ML dataset containing 25,000 eligible orders.

### **Oct 20 — Day 2: SLA Prediction Model Training**

* Implemented the model training pipeline in `src/ai/train_sla_model.py`.
* Trained and compared four models: Majority Baseline, Logistic Regression, Random Forest, and XGBoost.
* Evaluated model performance using Accuracy, ROC-AUC, PR-AUC, Precision, Recall, and F1-score.
* Selected Logistic Regression based on validation ROC-AUC.
* Achieved a test ROC-AUC of 0.6197 against the PRD target of 0.80.
* Identified class imbalance and model generalization challenges during evaluation.
* Saved the trained model and validation-based risk cutoffs in `models/sla_model.pkl`.
* Generated the model evaluation report and visualization.

### **Oct 21 — Day 3: SHAP Explainability**

* Implemented global SHAP explainability in `src/ai/shap_analysis.py`.
* Generated SHAP feature importance bar and summary dot plots.
* Exported mean absolute SHAP feature importance to CSV.
* Developed `src/ai/sla_predictor.py` for individual order risk scoring and explanations.
* Implemented Low, Medium, and High SLA risk classification using saved risk cutoffs.
* Added individual order explanations identifying the top contributing features and suggested operational actions.
* Successfully tested the predictor on sample test orders and verified all generated files.

### **Oct 22 — Day 4: SLA Risk Monitor**

* Created and integrated the SLA Risk Monitor Streamlit page.
* Scored 5,000 historical test orders using Logistic Regression.
* Added risk summaries, interactive charts, and high-risk order filtering.
* Integrated SHAP-based explanations and suggested operational actions.
* Displayed historical SLA outcomes and clarified that predictions are not live.
* Successfully tested all four dashboard pages and captured screenshots.

### Week 7 (Nov 2–20) — GenAI Layer Development and Evaluation

**Nov 2–6: SOP Knowledge Base and RAG Assistant**

* Created a knowledge base containing 10 operational SOP and reference documents.
* Implemented document loading, text chunking, and embedding generation using `all-MiniLM-L6-v2`.
* Integrated ChromaDB for vector storage and semantic retrieval.
* Implemented the RAG pipeline using LangChain components and Ollama with Qwen2.5:1.5b.
* Added MMR retrieval, relevance thresholding, SOP-grounded generation, and no-match handling.
* Implemented retrieval-only fallback for environments where the local language model is unavailable.
* Added deterministic rider delay procedure responses and damaged-item safety safeguards.
* Tested supported procedural questions and unrelated questions.

**Nov 7–13: AI Operations Copilot**

* Developed 11 deterministic Pandas-based operational tools in `src/ai/copilot_tools.py`.
* Implemented intent detection and query routing in `src/ai/copilot.py`.
* Integrated operational queries for SLA breaches, store performance, picking delays, rider assignment, stockouts, inventory accuracy, workload, exceptions, at-risk orders, and store summaries.
* Added SOP question routing and follow-up handling.
* Tested numerical outputs against the underlying operational datasets.

**Nov 14–18: Dashboard Integration**

* Developed the AI Operations Copilot dashboard page in `src/app/pages/page_05_copilot.py`.
* Developed the SOP Assistant dashboard page in `src/app/pages/page_06_sop.py`.
* Integrated both pages into the main Streamlit navigation.
* Tested generated responses and deterministic operational answers.
* Verified retrieval-only fallback functionality.

**Nov 19–20: GenAI Evaluation and Documentation**

* Created a 60-question evaluation dataset containing 30 SOP questions and 30 operational data questions.
* Implemented the evaluation runner in `src/ai/evaluate_genai.py`.
* Recorded answers, execution modes, sources, retrieval information, and response latency.
* Manually reviewed and graded all 60 evaluation responses.
* Achieved 93.3% answer accuracy, 96.7% groundedness, and a 3.3% hallucination rate.
* Achieved 96.7% SOP retrieval relevance and a mean response time of 4.9 seconds.
* Met all five specified evaluation targets.
* Documented the GenAI architecture, technology stack, configuration, design decisions, evaluation results, limitations, and future improvements in `docs/technical/genai_documentation.md`.
* Recorded the FR-016 scope deviation regarding unavailable live rider availability data.

**Nov 26: FastAPI Backend Development**

* Created the FastAPI application in `src/api/main.py`.
* Configured Uvicorn and integrated application data loading.
* Implemented the operational summary endpoint (`GET /api/v1/summary`) with optional store-level filtering.
* Implemented the historical SLA at-risk orders endpoint (`GET /api/v1/at-risk-orders`) using the trained prediction model.
* Implemented the exception management endpoint (`GET /api/v1/exceptions`) with severity and store filters.
* Implemented the AI Operations Copilot endpoint (`POST /api/v1/copilot`) for analytical and SOP-based natural-language questions.
* Implemented the standalone SOP Assistant endpoint (`POST /api/v1/sop`).
* Added request validation, error handling, and reusable Copilot/SOP assistant initialization.
* Verified all five API endpoints, health checks, route registration, and important validation scenarios.
* Verified interactive Swagger UI documentation and alternative ReDoc availability.
* Created `docs/technical/fastapi_documentation.md` covering endpoints, architecture, testing, and limitations.
* Confirmed that API responses use synthetic historical demonstration data rather than live operational feeds.

**Nov 11: API Automated Testing and Integration Verification**

* Created `tests/test_api.py` with eight automated API tests using FastAPI TestClient and Pytest.
* Tested API health, operational summary, unknown store handling, exception retrieval, historical SLA at-risk orders, Copilot responses, empty-question validation, and unsupported SOP queries.
* Identified and resolved a test initialization issue by configuring a pytest fixture to trigger the FastAPI application startup lifecycle.
* Executed the complete test suite successfully: 8 passed, 0 failed.
* Saved automated test execution output in `reports/pytest_results.txt`.
* Independently calculated SLA breach rate, average picking duration, and average rider assignment delay using the original CSV datasets and pandas.
* Verified KPI consistency against the established API and dashboard figures: 89.67% SLA breach rate, 13.03 minutes average picking duration, and 8.17 minutes average assignment delay.
* Updated `docs/technical/fastapi_documentation.md` with automated test results and independent KPI verification (test case D-01).

### Nov 12: End-to-End Integration Testing and Defect Resolution

* Completed the integration walkthrough across all six Streamlit dashboard pages and the FastAPI backend.
* Implemented a shared global store filter and verified consistent filtering across dashboard pages.
* Verified dashboard and API KPI consistency for all stores and ST044.
* Tested eight Copilot data questions, store-specific follow-ups, and four SOP procedures.
* Verified the SOP retrieval-only fallback by temporarily stopping Ollama.
* Created `docs/testing/defect_log.md` and documented integration defects.
* Resolved DEF-02: Store-wise operational exception ranking.
* Resolved DEF-03: High-risk SLA order count.
* Resolved DEF-04: Standardized SLA breach calculations and introduced a separate late delivery rate.
* Independently verified the updated KPI calculations against the original datasets.
* Updated `docs/technical/fastapi_documentation.md` with KPI definitions and verification results.

**Integration scope:** Synthetic historical demonstration data. The SLA risk monitor does not represent live predictions.