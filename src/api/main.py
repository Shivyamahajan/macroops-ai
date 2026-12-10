import os
from functools import lru_cache
from typing import Optional

from src.analytics.exception_engine import detect_exceptions
from fastapi import FastAPI, HTTPException, Query
from src.analytics.load_data import load_all, load_master
from src.analytics.kpi_calculator import calculate_all_kpis
from pydantic import BaseModel, Field
from src.ai.copilot import OperationsCopilot
from src.ai.sop_factory import create_sop_assistant

app = FastAPI(
    title="MacroOps AI API",
    description=(
        "Backend API for the MacroOps AI quick-commerce "
        "operations management demonstration platform. "
        "Uses synthetic historical data."
    ),
    version="1.0.0",
)

# Shared application data
DATA = None
MASTER = None
class CopilotRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)


@lru_cache(maxsize=1)
def sop():
    try:
        return create_sop_assistant()
    except Exception:
        return None


@lru_cache(maxsize=1)
def copilot():
    return OperationsCopilot(sop())


@lru_cache(maxsize=1)
def scored_orders():
    from src.ai.feature_engineering import build_ml_table, time_split
    from src.ai.sla_predictor import SLAPredictor
    table, _ = build_ml_table(load_master())
    _, _, test = time_split(table)
    return SLAPredictor().score(test.tail(5000))


@app.on_event("startup")
def load_application_data():
    global DATA, MASTER

    DATA = load_all()
    MASTER = load_master()

    print("MacroOps AI datasets loaded successfully.")

def check_store(store_id: Optional[str] = None):
    if store_id is None:
        return

    available_stores = DATA["orders"]["store_id"].astype(str).str.upper()

    if store_id.upper() not in available_stores.values:
        raise HTTPException(
            status_code=404,
            detail=f"Store {store_id} not found.",
        )

@app.get("/")
def root():
    return {
        "message": "Welcome to MacroOps AI API",
        "version": "1.0.0",
        "data_scope": "synthetic_historical",
    }


@app.get("/health")
def health_check():
    model_exists = os.path.exists("models/sla_model.pkl")
    knowledge_base_exists = os.path.exists("data/vector_db")

    return {
        "status": "healthy",
        "service": "MacroOps AI API",
        "components": {
            "api": "available",
            "sla_model": (
                "available" if model_exists else "missing"
            ),
            "knowledge_base": (
                "available" if knowledge_base_exists else "missing"
            ),
        },
        "data_scope": "synthetic_historical",
    }
@app.get("/api/v1/summary")
def operational_summary(store_id: str = None):
    try:
        kpis = calculate_all_kpis(
            data=DATA,
            master=MASTER,
            store_id=store_id,
        )

        return {
            "status": "success",
            "data_scope": "synthetic_historical",
            "kpis": kpis,
        }

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )
@app.get("/api/v1/at-risk-orders")
@app.get("/api/v1/at-risk-orders")
def get_at_risk_orders(
    store_id: Optional[str] = None,
    limit: int = Query(20, ge=1, le=200),
):
    check_store(store_id)

    try:
        scored = scored_orders()

        if store_id:
            scored = scored[
                scored["store_id"].astype(str).str.upper()
                == store_id.upper()
            ]

        columns = [
            "order_id",
            "store_id",
            "risk_probability",
            "risk_tier",
        ]

        return {
            "status": "success",
            "mode": "demonstration (historical test-period orders)",
            "data_scope": "synthetic_historical",
            "items": (
                scored.sort_values(
                    "risk_probability",
                    ascending=False,
                )
                .head(limit)[columns]
                .round(4)
                .to_dict(orient="records")
            ),
        }

    except FileNotFoundError:
        raise HTTPException(
            status_code=503,
            detail="SLA model not trained.",
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )
@app.get("/api/v1/exceptions")
def get_exceptions(
    limit: int = 100,
    severity: str = None,
    store_id: str = None,
):
    if limit < 1 or limit > 1000:
        raise HTTPException(
            status_code=400,
            detail="limit must be between 1 and 1000.",
        )

    allowed_severities = ["Critical", "High", "Medium"]

    if severity and severity not in allowed_severities:
        raise HTTPException(
            status_code=400,
            detail="severity must be Critical, High, or Medium.",
        )

    try:
        exceptions = detect_exceptions(limit=10000000)

        if severity:
            exceptions = exceptions[
                exceptions["severity"] == severity
            ]

        if store_id:
            exceptions = exceptions[
                exceptions["store_id"].astype(str).str.upper()
                == store_id.upper()
            ]

        total = len(exceptions)
        exceptions = exceptions.head(limit)

        return {
            "status": "success",
            "data_scope": "synthetic_historical",
            "total_matching": total,
            "returned": len(exceptions),
            "filters": {
                "severity": severity,
                "store_id": store_id,
            },
            "exceptions": exceptions.to_dict(orient="records"),
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )
@app.post("/api/v1/copilot")
def ask_copilot(request: CopilotRequest):
    question = request.question.strip()

    try:
        result = copilot().ask(question)
        table = result.get("table")

        return {
            "status": "success",
            "data_scope": "synthetic_historical",
            "question": question,
            "answer": result["answer"],
            "intent": result["intent"],
            "mode": result["mode"],
            "sources": result["sources"],
            "latency_ms": round(result["latency_ms"], 2),
            "data": (
                table.to_dict(orient="records")
                if table is not None else []
            ),
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )
@app.post("/api/v1/sop")
def ask_sop(request: CopilotRequest):
    question = request.question.strip()

    assistant = sop()

    if assistant is None:
        raise HTTPException(
            status_code=503,
            detail="Knowledge base not built.",
        )

    try:
        result = assistant.ask(question)

        return {
            "status": "success",
            "data_scope": "synthetic_historical",
            "question": question,
            "answer": result["answer"],
            "mode": result["mode"],
            "sources": result["sources"],
            "latency_ms": round(result["latency_ms"], 2),
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )