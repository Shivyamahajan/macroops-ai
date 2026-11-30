
import sys

sys.path.append(".")

import pytest
from fastapi.testclient import TestClient
from src.api.main import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_summary_has_kpis(client):
    response = client.get("/api/v1/summary")
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "success"
    assert "kpis" in data
    assert "order_volume" in data["kpis"]


def test_summary_unknown_store_404(client):
    response = client.get(
        "/api/v1/summary?store_id=ST999"
    )
    assert response.status_code == 404


def test_exceptions_limit_and_summary(client):
    response = client.get(
        "/api/v1/exceptions?limit=5"
    )
    assert response.status_code == 200

    data = response.json()
    assert len(data["exceptions"]) <= 5
    assert data["total_matching"] > 0

def test_at_risk_count(client):
    response = client.get(
        "/api/v1/at-risk-orders?limit=3"
    )
    assert response.status_code == 200
    assert len(response.json()["items"]) == 3


def test_copilot_breach_rate(client):
    response = client.post(
        "/api/v1/copilot",
        json={"question": "What is the SLA breach rate?"},
    )
    assert response.status_code == 200

    data = response.json()
    assert "SLA breach rate" in data["answer"]


def test_copilot_rejects_empty(client):
    response = client.post(
        "/api/v1/copilot",
        json={"question": ""},
    )
    assert response.status_code == 422


def test_sop_unrelated_gets_no_match(client):
    response = client.post(
        "/api/v1/sop",
        json={"question": "best pizza in Mumbai"},
    )
    assert response.status_code == 200
    assert response.json()["mode"] == "no_match"
