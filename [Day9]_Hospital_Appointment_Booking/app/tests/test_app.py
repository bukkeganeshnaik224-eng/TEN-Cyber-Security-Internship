from datetime import date, timedelta
import pytest
from app.app import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as client:
        yield client


def payload():
    return {
        "name": "Alex Kumar",
        "email": "alex@example.test",
        "date": (date.today() + timedelta(days=3)).isoformat(),
        "department": "General Medicine",
    }


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_valid_booking(client):
    response = client.post("/appointments", json=payload())
    assert response.status_code == 201


@pytest.mark.parametrize("field,value", [
    ("name", "A"), ("name", ""), ("email", "bad-email"),
    ("date", "not-a-date"), ("department", "Unknown"),
])
def test_invalid_fields(client, field, value):
    data = payload()
    data[field] = value
    response = client.post("/appointments", json=data)
    assert response.status_code == 400
    assert field in response.get_json()["fields"]


def test_past_date_rejected(client):
    data = payload()
    data["date"] = (date.today() - timedelta(days=1)).isoformat()
    response = client.post("/appointments", json=data)
    assert response.status_code == 400
    assert "date" in response.get_json()["fields"]


def test_non_json_rejected(client):
    assert client.post("/appointments", data="name=Alex").status_code == 400


def test_malformed_json_rejected(client):
    response = client.post("/appointments", data='{"name":',
                           content_type="application/json")
    assert response.status_code == 400


def test_unknown_route(client):
    response = client.get("/missing")
    assert response.status_code == 404
    assert "error" in response.get_json()
