# MacroOps AI — API Documentation

## 1. Overview

MacroOps AI exposes its analytics, historical SLA risk scoring, operational exceptions, and Generative AI capabilities through a REST API built with FastAPI.

**Base URL (local development):** `http://127.0.0.1:8000`

**API version:** 1.0.0

**Data scope:** Synthetic historical demonstration data.

Interactive API documentation is available at `/docs`.

## 2. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root welcome and API version |
| GET | `/health` | API and component availability |
| GET | `/api/v1/summary` | Operational KPI summary |
| GET | `/api/v1/at-risk-orders` | Historical SLA risk scores |
| GET | `/api/v1/exceptions` | Operational exception records |
| POST | `/api/v1/copilot` | Natural-language operational queries |
| POST | `/api/v1/sop` | SOP-based procedural queries |

## 3. Endpoint Details

### 3.1 Root Endpoint

**Method:** GET  
**Route:** `/`

Returns a welcome message, API version, and data scope.

Example response:

```json
{
  "message": "Welcome to MacroOps AI API",
  "version": "1.0.0",
  "data_scope": "synthetic_historical"
}
```

### 3.2 Health Check

**Method:** GET  
**Route:** `/health`

Checks API availability and whether the expected SLA model and vector database paths exist.

Example response:

```json
{
  "status": "healthy",
  "service": "MacroOps AI API",
  "components": {
    "api": "available",
    "sla_model": "available",
    "knowledge_base": "available"
  },
  "data_scope": "synthetic_historical"
}
```

Note: Component availability is based on filesystem path checks, not full runtime validation.

### 3.3 Operational KPI Summary

**Method:** GET  
**Route:** `/api/v1/summary`

Returns calculated operational KPIs. An optional store filter can be supplied.

Example request:

`GET /api/v1/summary?store_id=ST044`

Example response structure:

```json
{
  "status": "success",
  "data_scope": "synthetic_historical",
  "kpis": {
    "sla_breach_rate": {},
    "late_delivery_rate": {},
    "on_time_delivery_rate": {},
    "avg_pick_duration": {},
    "avg_assignment_delay": {}
  }
}
```

The KPI values and details are calculated by the project's KPI calculation module.

### 3.4 Historical SLA At-Risk Orders

**Method:** GET  
**Route:** `/api/v1/at-risk-orders`

Returns orders scored by the trained SLA prediction model using the held-out historical test dataset.

**Query parameters:**

| Parameter | Type | Default | Description |
|---|---|---|---|
| `store_id` | String | None | Optional store filter |
| `limit` | Integer | 20 | Number of records (1–200) |

Example request:

`GET /api/v1/at-risk-orders?limit=5`

Example response:

```json
{
  "status": "success",
  "mode": "demonstration (historical test-period orders)",
  "data_scope": "synthetic_historical",
  "items": [
    {
      "order_id": "ORD-069643",
      "store_id": "ST080",
      "risk_probability": 0.9155,
      "risk_tier": "High"
    }
  ]
}
```

Risk scores are generated for historical demonstration purposes and are not live predictions.

### 3.5 Operational Exceptions

**Method:** GET  
**Route:** `/api/v1/exceptions`

Returns detected operational exceptions with optional severity and store filters.

**Query parameters:**

| Parameter | Type | Default | Description |
|---|---|---|---|
| `limit` | Integer | 100 | Number of records (1–1000) |
| `severity` | String | None | Critical, High, or Medium |
| `store_id` | String | None | Optional store filter |

Example request:

`GET /api/v1/exceptions?limit=5&severity=High`

Example response structure:

```json
{
  "status": "success",
  "data_scope": "synthetic_historical",
  "total_matching": 0,
  "returned": 0,
  "filters": {
    "severity": "High",
    "store_id": null
  },
  "exceptions": []
}
```

The example illustrates the response structure; actual counts depend on the dataset and filters.

### 3.6 Operations Copilot

**Method:** POST  
**Route:** `/api/v1/copilot`

Accepts a natural-language question and returns an operational answer using deterministic data tools and SOP routing where applicable.

**Request body:**

```json
{
  "question": "What is the SLA breach rate?"
}
```

**Example response:**

```json
{
  "status": "success",
  "data_scope": "synthetic_historical",
  "question": "What is the SLA breach rate?",
  "answer": "The SLA breach rate is 89.7% (89,674 out of 100,000 orders).",
  "intent": "breach",
  "mode": "data",
  "sources": ["orders.csv (sla_breached)"],
  "latency_ms": 1408.27,
  "data": []
}
```

The Copilot uses a cached application instance. Its conversation context may be shared between API callers.

### 3.7 SOP Assistant

**Method:** POST  
**Route:** `/api/v1/sop`

Accepts a procedural question and retrieves relevant SOP information from the knowledge base.

**Request body:**

```json
{
  "question": "What should staff do when inventory discrepancy exceeds 10 units?"
}
```

**Example response structure:**

```json
{
  "status": "success",
  "data_scope": "synthetic_historical",
  "question": "What should staff do when inventory discrepancy exceeds 10 units?",
  "answer": "Procedure retrieved from the relevant inventory SOP.",
  "mode": "generated",
  "sources": ["inventory_discrepancy"],
  "latency_ms": 29282.42
}
```

If the knowledge base is unavailable, the endpoint returns HTTP 503. Unsupported questions may return a no-match response.

## 4. HTTP Error Handling

| HTTP Status | Meaning | Example |
|---|---|---|
| 400 | Invalid exception query parameter | Unsupported severity or invalid exception limit |
| 404 | Resource not found | Unknown store in summary or at-risk endpoint |
| 422 | Request validation failure | Copilot/SOP question shorter than 3 or longer than 500 characters; at-risk limit outside 1–200 |
| 500 | Internal server error | Unexpected processing failure |
| 503 | Required component unavailable | SLA model not trained or SOP knowledge base not built |

Example unknown-store response:

```json
{
  "detail": "Store ST999 not found."
}
```

Example invalid question response:

```json
{
  "detail": [
    {
      "type": "string_too_short",
      "loc": ["body", "question"],
      "msg": "String should have at least 3 characters"
    }
  ]
}
```

## 5. Interactive API Documentation

FastAPI automatically generates interactive Swagger UI documentation.

**Local URL:** `http://127.0.0.1:8000/docs`

The interface allows developers to:
- View available routes and methods.
- Inspect request parameters and schemas.
- Submit API requests.
- Review response bodies and HTTP status codes.

## 6. Implementation Details

- **Framework:** FastAPI
- **Data processing:** Pandas
- **Validation:** Pydantic
- **SLA prediction:** Scikit-learn-based model pipeline
- **GenAI runtime:** Ollama with Qwen2.5:1.5b
- **Retrieval:** ChromaDB and all-MiniLM-L6-v2 embeddings
- **Caching:** Python `lru_cache` for the SOP assistant, Copilot, and scored orders.

## 7. Known Limitations

1. **Synthetic historical data:** The API operates on synthetic historical quick-commerce records, not live store operations.
2. **Historical risk scoring:** At-risk orders are scored from the held-out historical test period, not real-time incoming orders.
3. **Shared Copilot context:** The cached Copilot instance can retain conversation context shared between API callers.
4. **No authentication:** API endpoints do not currently implement authentication or authorization.
5. **Health-check scope:** The health endpoint checks filesystem paths for the model and vector database; it does not verify their complete runtime functionality.
6. **Demonstration deployment:** The current API is intended for project demonstration and testing, not production deployment.

## 8. Related Files

- API implementation: `src/api/main.py`
- Automated API tests: `tests/test_api.py`
- API technical documentation: `docs/technical/fastapi_documentation.md`
- Test plan: `docs/testing/test_plan.md`
- Test execution report: `reports/pytest_results.txt`