
# MacroOps AI — FastAPI Documentation

## 1. Overview

MacroOps AI provides a REST API backend for the Quick-Commerce Operations Management Platform.

The API exposes operational KPIs, historical SLA risk predictions, exception records, an AI Operations Copilot, and an SOP Assistant.

**Technology stack:**
- FastAPI
- Uvicorn
- Pydantic
- Pandas
- Scikit-learn / XGBoost
- ChromaDB
- LangChain
- Ollama (Qwen2.5:1.5b)

**Data scope:** Synthetic historical demonstration data.

## 2. Running the API

Activate the project virtual environment and run:

```powershell
uvicorn src.api.main:app --reload
```

Base URL:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

Alternative documentation:

`http://127.0.0.1:8000/redoc`

## 3. API Endpoints

### 3.1 Health Check

**GET** `/health`

Checks whether the API service is responding.

Example response:

```json
{
  "status": "healthy",
  "service": "MacroOps AI API"
}
```

### 3.2 Operational Summary

**GET** `/api/v1/summary`

Returns operational KPIs across all stores or for a selected store.

**SLA KPI definitions:**

- `sla_breach_rate`: Percentage of all orders with `sla_breached = True`. This includes all order statuses, including delivered, cancelled, and failed orders.
- `late_delivery_rate`: Percentage of late deliveries among delivered orders only (`Delivered_Late / (Delivered_Late + Delivered_On_Time)`).
- `on_time_delivery_rate`: Percentage of on-time deliveries among delivered orders only.

These metrics use different denominators and should not be interpreted as interchangeable.

Query parameter:
- `store_id` (optional): Store identifier, e.g. ST044.

Example:

`GET /api/v1/summary?store_id=ST044`

Returns:
- Order volume
- Delivered orders
- SLA breach rate
- On-time delivery rate
- Average delivery delay
- Average picking duration
- Average assignment delay
- Missing-item rate
- Inventory accuracy
- Stockout rate
- Task completion rate
- Cancellation rate

Invalid store IDs return HTTP 404.

### 3.3 At-Risk Orders

**GET** `/api/v1/at-risk-orders`

Returns historical orders ranked by predicted SLA breach risk using the trained SLA prediction model.

Query parameters:
- `limit` (optional): Number of orders to return. Default: 20. Allowed range: 1–200.
- `store_id` (optional): Filter results by store identifier, e.g. ST044.

Examples:

`GET /api/v1/at-risk-orders?limit=5`

`GET /api/v1/at-risk-orders?store_id=ST044&limit=5`

Returns:
- Order ID
- Store ID
- Risk probability
- Risk tier
- Data scope and demonstration mode

Predictions are generated from the historical test-period dataset (up to 5,000 test records) and sorted by descending risk probability.

Invalid store IDs return HTTP 404. Invalid limits return HTTP 422.

The endpoint uses the trained SLA prediction model (`models/sla_model.pkl`). Scored results are cached for reuse during the API process.

### 3.4 Exception Management

**GET** `/api/v1/exceptions`

Returns rule-detected operational exceptions.

Query parameters:
- `limit` (optional): Maximum records to return. Default: 100. Range: 1–1000.
- `severity` (optional): Critical, High, or Medium.
- `store_id` (optional): Filter by store.

Example:

`GET /api/v1/exceptions?limit=10&severity=High&store_id=ST082`

Returns:
- Exception ID
- Exception type
- Severity
- Entity ID
- Store ID
- Description
- Recommended action
- Status
- Detection timestamp

Invalid filters return HTTP 400.

### 3.5 AI Operations Copilot

**POST** `/api/v1/copilot`

Accepts natural-language questions about operational performance and operational procedures.

Request body:

```json
{
  "question": "What is the overall SLA breach rate?"
}
```

Question validation:
- Minimum length: 3 characters.
- Maximum length: 500 characters.
- Invalid or empty questions return HTTP 422.

Example response:

```json
{
  "status": "success",
  "data_scope": "synthetic_historical",
  "question": "What is the overall SLA breach rate?",
  "answer": "SLA breach rate across all stores: 89.7% (89,674 of 100,000 orders).",
  "intent": "breach",
  "mode": "data",
  "sources": ["orders.csv (sla_breached)"],
  "latency_ms": 1408.27,
  "data": []
}
```

Supported capabilities:
- Operational KPI questions
- Store performance analysis
- Picking and assignment delays
- Inventory and stockout analysis
- Exception analysis
- Historical SLA risk queries
- SOP-based procedural questions
- Follow-up questions using store context

For procedural questions, the Copilot routes requests to the SOP Assistant and returns `mode: "sop"`. Analytical questions use deterministic data tools and return `mode: "data"`.

The response includes the answer, detected intent when applicable, execution mode, source references, response time, and optional tabular data.

The Copilot instance is cached and reused across requests. Follow-up context is shared within the demonstration API process.

### 3.6 SOP Assistant

**POST** `/api/v1/sop`

Accepts natural-language questions about operational procedures.

Request body:

```json
{
  "question": "What is the escalation process for an SLA breach?"
}
```

Question validation:
- Minimum length: 3 characters.
- Maximum length: 500 characters.
- Invalid or empty questions return HTTP 422.

Returns:
- Original question
- Generated or retrieval-based procedural answer
- Execution mode (`generated`, `retrieval_only`, or `no_match`)
- Retrieved SOP source documents
- Response time in milliseconds
- Data scope

The assistant uses ChromaDB retrieval and the locally hosted Qwen2.5 model through Ollama.

If no relevant procedure is found, the assistant returns:

`No matching procedure found in the SOPs.`

The assistant is initialized lazily and cached for reuse across requests. Model initialization can increase the latency of the first request.

## 4. Error Handling

| HTTP status | Meaning |
|---|---|
| 200 | Request successful |
| 400 | Invalid query parameter or request condition |
| 404 | Requested store not found |
| 422 | Request validation failed, including invalid limits or question length |
| 500 | Internal server or processing error |
| 503 | Required SLA model or SOP knowledge base unavailable |

FastAPI and Pydantic validate query parameters and request bodies automatically. Error responses include details describing the validation failure.

## 5. Architecture

The API integrates existing project modules:

- `src/analytics/load_data.py` — dataset loading
- `src/analytics/kpi_calculator.py` — KPI calculations
- `src/analytics/exception_engine.py` — exception detection
- `src/ai/copilot_tools.py` — deterministic analytical tools
- `src/ai/copilot.py` — natural-language operations routing
- `src/ai/rag_pipeline.py` — SOP retrieval and generation
- `src/api/main.py` — FastAPI application and endpoints

The Copilot and SOP assistant are initialized lazily and reused across requests.

## 6. Testing

The API was tested using PowerShell requests, the interactive Swagger UI, and automated tests using Pytest.

**Automated API tests**

Eight automated tests were executed using FastAPI TestClient:

| Test scenario | Result |
|---|---|
| Health check | Passed |
| Operational summary KPI response | Passed |
| Unknown store returns 404 | Passed |
| Exception retrieval and limit | Passed |
| At-risk order count | Passed |
| Copilot SLA breach question | Passed |
| Empty Copilot question returns 422 | Passed |
| Unsupported SOP question returns `no_match` | Passed |

**Test execution summary:**
- Total tests: 8
- Passed: 8
- Failed: 0
- Test framework: Pytest 9.2.0
- Results saved in `reports/pytest_results.txt`

**Independent KPI verification — Test case D-01**

KPI values were independently calculated from the original CSV datasets using pandas and compared with the API and dashboard figures.

| KPI | Independent calculation | API/dashboard value | Result |
|---|---:|---:|---|
| SLA breach rate (all orders) | 89.67% | 89.67% | Match |
| Late delivery rate (delivered orders only) | 89.68% | 89.68% | Match |
| Average pick duration | 13.03 min | 13.03 min | Match |
| Average assignment delay | 8.17 min | 8.17 min | Match |

The SLA breach rate uses the `sla_breached` flag across all orders, while the late delivery rate considers only delivered orders. Both metrics were independently verified for all stores and the ST044 store filter. The API and dashboard use the same KPI calculation logic.

**Additional API checks**

- Store-specific KPI summary and invalid store handling
- Exception severity and store filtering
- Invalid limit validation
- Store-specific SLA risk filtering
- Copilot analytical and procedural questions
- SOP inventory discrepancy retrieval
- Unsupported SOP question handling
- Empty-question validation

All eight automated tests passed. The independent KPI comparison also matched the expected project figures.

The API tests use synthetic historical demonstration data. Automated test output is retained in `reports/pytest_results.txt`.

## 7. Limitations

1. The platform uses synthetic historical datasets rather than live operational feeds.
2. SLA predictions are based on a trained demonstration model and historical test-period records.
3. Exception detection is based on predefined rules.
4. AI-generated SOP responses depend on retrieved knowledge-base documents and may require human verification.
5. Response latency depends on local model initialization and hardware.
6. The current API is a demonstration backend and is not deployed as a production service.
7. Authentication, authorization, production database integration, and live monitoring are outside the current implementation scope.

## 8. Conclusion

The FastAPI backend exposes the MacroOps AI analytics and GenAI capabilities through structured REST endpoints. It provides a foundation for integrating operational dashboards, analytical services, historical SLA risk monitoring, and SOP-based assistance.
