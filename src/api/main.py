import os
from src.analytics.exception_engine import detect_exceptions
from fastapi import FastAPI
from fastapi import HTTPException
from src.analytics.load_data import load_all, load_master
from src.analytics.kpi_calculator import calculate_all_kpis
from src.ai.copilot_tools import at_risk_orders
from pydantic import BaseModel, Field
from src.ai.copilot import OperationsCopilot
from src.ai.rag_pipeline import SOPAssistant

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
# Shared AI Copilot instance
COPILOT = None


class CopilotRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)


def get_copilot():
    global COPILOT

    if COPILOT is None:
        sop_assistant = SOPAssistant()
        COPILOT = OperationsCopilot(sop_assistant=sop_assistant)

    return COPILOT


@app.on_event("startup")
def load_application_data():
    global DATA, MASTER

    DATA = load_all()
    MASTER = load_master()

    print("MacroOps AI datasets loaded successfully.")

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
def get_at_risk_orders(n: int = 5):
    if n < 1 or n > 100:
        raise HTTPException(
            status_code=400,
            detail="n must be between 1 and 100.",
        )

    try:
        result = at_risk_orders(n=n)

        table = result["table"]

        return {
            "status": "success",
            "data_scope": "synthetic_historical",
            "message": result["text"],
            "orders": (
                table.to_dict(orient="records")
                if table is not None else []
            ),
            "source": result["source"],
        }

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

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty.",
        )

    try:
        copilot = get_copilot()
        result = copilot.ask(question)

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

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty.",
        )

    try:
        copilot = get_copilot()
        result = copilot.sop.ask(question)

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