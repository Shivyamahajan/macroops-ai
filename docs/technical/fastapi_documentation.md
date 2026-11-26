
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

Returns historical orders ranked by predicted SLA breach risk.

Query parameter:
- `n` (optional): Number of orders to return. Default: 5. Allowed range: 1–100.

Example:

`GET /api/v1/at-risk-orders?n=10`

Returns:
- Historical order information
- Risk probabilities
- Risk tiers
- Prediction message
- Model source

Uses the trained SLA prediction model (`models/sla_model.pkl`).

Invalid limits return HTTP 400.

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

Accepts natural-language questions about operational performance.

Request body:

```json
{
  "question": "What is the overall SLA breach rate?"
}
```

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
  "latency_ms": 923.33,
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

The response includes the detected intent, execution mode, source references, response time, and optional tabular data.

### 3.6 SOP Assistant

**POST** `/api/v1/sop`

Accepts natural-language questions about operational procedures.

Request body:

```json
{
  "question": "What is the escalation process for an SLA breach?"
}
```

Returns:
- Generated procedural answer
- Execution mode
- Retrieved SOP source documents
- Response time

The assistant uses ChromaDB retrieval and the locally hosted Qwen2.5 model through Ollama.

## 4. Error Handling

| HTTP status | Meaning |
|---|---|
| 200 | Request successful |
| 400 | Invalid query parameter or empty question |
| 404 | Requested store not found |
| 422 | Request validation failed |
| 500 | Internal server or processing error |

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

The following tests were performed:

- API health check
- Operational summary for all stores
- Store-specific KPI summary
- Invalid store ID handling
- At-risk order retrieval
- Invalid at-risk order limit
- Exception retrieval
- Severity filtering
- Store filtering
- Invalid severity handling
- Copilot analytical question
- Copilot procedural question
- Standalone SOP question
- Empty-question validation
- Swagger UI route verification

All tested scenarios returned the expected responses.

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
