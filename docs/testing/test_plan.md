
# MacroOps AI — Test Plan

## 1. Scope

This test plan covers functional and integration testing of the MacroOps AI platform, including the six-page Streamlit dashboard, FastAPI endpoints, data quality and KPI calculations, Generative AI components (Operations Copilot and SOP Assistant), and error handling. Testing uses synthetic historical demonstration data.

## 2. Test Environment

| Component | Environment |
|---|---|
| Operating System | Windows |
| Python | 3.11.9 |
| API Framework | FastAPI |
| Dashboard | Streamlit |
| Testing Framework | pytest 9.2.0 |
| LLM Runtime | Ollama |
| LLM Model | qwen2.5:1.5b |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Dataset | Synthetic historical quick-commerce data |
| Total Dataset Records | 200,000 |
| Master Dataset | 100,000 orders |

## 3. Test Cases

| ID | Area | Test | Expected | Result | Notes |
|---|---|---|---|---|---|
| F-01 | Dashboard | Overview loads with 6 KPI cards | Values match `kpi_calculator` | Pass | Overview KPIs verified against API and independent calculations |
| F-02 | Dashboard | Store filter ST044 | All pages change to that store | | Shared filter implemented; full-page verification not recorded |
| F-03 | Exceptions | Filter High and download CSV | Only High rows in file | | Not independently verified |
| F-04 | Inventory | Stockout alert visible | 3 stockouts listed | Pass | Inventory dashboard and Copilot both reported 3 stockouts |
| F-05 | SLA page | Select an order | 3 factors and an action shown | Pass | Historical risk explanation and suggested action verified |
| F-06 | Copilot | Follow-up "and for ST012?" | Reuses previous intent | Pass | ST044 followed by ST012 store summary verified |
| A-01 to A-08 | API | Automated pytest API suite | All tests pass | Pass | 8 passed, 0 failed; 63.35 seconds |
| D-01 | Data | KPIs vs independent pandas | Match within rounding | Pass | All-store and ST044 SLA and late-delivery rates verified |
| D-02 | Data | Master dataset row count | 100,000 | Pass | 100,000 rows confirmed |
| D-03 | Data | Leakage assertion | No leaky column in features | | Explicit assertion not separately verified |
| G-01 | GenAI | Unanswerable SOP question | No-match message | Pass | Unsupported pizza procedure returned no-match |
| G-02 | GenAI | Ollama stopped | Retrieval-only fallback | Pass | Fallback verified with Ollama stopped |
| E-01 | Error | Unknown store via API | 404 | Pass | ST999 returned HTTP 404 |

**Test suite note:** The current `tests/test_api.py` contains eight automated tests, not nine. All eight passed. A ninth test has not been counted or claimed.

## 4. GenAI Evaluation Plan — Week 9

### Evaluation dataset

| Question category | Planned questions |
|---|---:|
| SOP and procedural questions | 30 |
| Operational data questions | 30 |
| **Total** | **60** |

### Evaluation metrics and targets

| Metric | Target |
|---|---|
| Answer accuracy | Above 90% |
| Groundedness | Above 95% |
| Hallucination rate | Below 5% |
| Retrieval relevance | Above 90% |
| Mean response time | Under 5 seconds |
| User satisfaction | Above 4 out of 5 |

### Evaluation responsibilities

- User acceptance testing: Informal testing completed on 8 December 2026 with two participants. 
- Both completed all four predefined scenarios. 
- No formal satisfaction questionnaire was conducted.

## 5. Known Testing Limitations

- The dataset contains synthetic historical records, not live operational data.
- SLA risk predictions are demonstrated using held-out historical test-period orders.
- The Copilot instance maintains shared conversation memory between API callers.
- The API does not currently implement authentication.
- The automated API suite contains eight tests; additional coverage may be added later.
- Some dashboard and data checks remain pending and are intentionally left blank in the results column.
- Informal UAT was completed with two participants; formal business approval and independent second-reviewer validation remain pending.

## 6. Week 9 GenAI Evaluation Results

### 6.1 Evaluation Dataset

The original 60-question evaluation dataset was divided into development and held-out test splits.

| Category | Development | Held-out Test | Total |
|---|---:|---:|---:|
| SOP and procedural questions | 5 | 25 | 30 |
| Operational data questions | 5 | 25 | 30 |
| **Total** | **10** | **50** | **60** |

All 10 development questions and all 50 held-out test questions were manually graded.

### 6.2 Development Evaluation Results

| Metric | Result | Target |
|---|---:|---:|
| Answer accuracy | 100% | >90% |
| Groundedness | 100% | >95% |
| Hallucination rate | 0% | <5% |
| SOP retrieval relevance | 100% | >90% |
| Mean response time | 4.1 seconds | <5 seconds |
| Responses under 5 seconds | 70% | Informational |

### 6.3 Held-out Test Evaluation Results

| Metric | Result | Target | Status |
|---|---:|---:|---|
| Answer accuracy | 90% | >90% | Not met |
| Groundedness | 92% | >95% | Not met |
| Hallucination rate | 8% | <5% | Not met |
| SOP retrieval relevance | 88% | >90% | Not met |
| Mean response time | 4.5 seconds | <5 seconds | Met |
| Responses under 5 seconds | 68% | Informational | — |

### 6.4 Evaluation Observations

The held-out evaluation identified the following areas for future improvement:

- Some generated SOP responses contained malformed or repetitive content.
- Some escalation responses did not identify the most appropriate authority clearly.
- One missing-item procedure response omitted an important three-minute requirement.
- One unrelated SOP response was generated instead of abstaining.
- A customer wait-time question received a procedural response instead of a data-based answer.
- Unsupported live operational information was handled through appropriate no-match responses.

These observations are recorded for future development. The held-out test results were not used to tune or modify the system during this evaluation cycle.

### 6.5 Evaluation Artifacts

| Artifact | File |
|---|---|
| Evaluation questions | `tests/genai_eval_questions.csv` |
| Development raw results | `reports/genai_eval_dev_raw.csv` |
| Development graded backup | `reports/genai_eval_dev_graded_backup.csv` |
| Held-out test raw results | `reports/genai_eval_test_raw.csv` |
| Held-out test graded backup | `reports/genai_eval_test_graded_backup.csv` |
| Evaluation harness | `src/ai/evaluate_genai.py` |

### 6.6 Evaluation Limitations

- The development split contains only 10 questions and the held-out test split contains 50 questions.
- Manual grading involves evaluator judgment.
- Independent second-reviewer validation remains pending. Informal user acceptance testing was completed separately with two participants on 8 December 2026.
- Response times depend on local hardware and model availability.
- The evaluation uses synthetic historical demonstration data, not live operational data.
- Results should not be generalized to all operational queries without further testing.