from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_ticket():
    ticket_data = {
        "title": "Test login issue",
        "description": "User cannot log in to the internal system.",
        "category": "Account",
        "priority": "high",
        "requester_name": "Test User",
        "assigned_to": "Helpdesk"
    }

    response = client.post("/tickets", json=ticket_data)

    assert response.status_code == 200

    data = response.json()
    assert data["title"] == ticket_data["title"]
    assert data["description"] == ticket_data["description"]
    assert data["category"] == ticket_data["category"]
    assert data["priority"] == ticket_data["priority"]
    assert data["status"] == "open"
    assert data["requester_name"] == ticket_data["requester_name"]
    assert data["assigned_to"] == ticket_data["assigned_to"]
    assert data["closed_at"] is None

    # Clean up test data
    ticket_id = data["id"]
    client.delete(f"/tickets/{ticket_id}")


def test_get_ticket_by_id():
    ticket_data = {
        "title": "Test network issue",
        "description": "User cannot connect to VPN.",
        "category": "Network",
        "priority": "medium",
        "requester_name": "Network Test User",
        "assigned_to": "Support Team"
    }

    create_response = client.post("/tickets", json=ticket_data)
    assert create_response.status_code == 200

    created_ticket = create_response.json()
    ticket_id = created_ticket["id"]

    get_response = client.get(f"/tickets/{ticket_id}")

    assert get_response.status_code == 200

    data = get_response.json()
    assert data["id"] == ticket_id
    assert data["title"] == ticket_data["title"]
    assert data["category"] == "Network"

    # Clean up test data
    client.delete(f"/tickets/{ticket_id}")


def test_update_ticket_status_to_closed():
    ticket_data = {
        "title": "Test software issue",
        "description": "Application does not start.",
        "category": "Software",
        "priority": "low",
        "requester_name": "Software Test User",
        "assigned_to": "Helpdesk"
    }

    create_response = client.post("/tickets", json=ticket_data)
    assert create_response.status_code == 200

    ticket_id = create_response.json()["id"]

    update_response = client.patch(
        f"/tickets/{ticket_id}/status",
        json={"status": "closed"}
    )

    assert update_response.status_code == 200

    data = update_response.json()
    assert data["status"] == "closed"
    assert data["closed_at"] is not None

    # Clean up test data
    client.delete(f"/tickets/{ticket_id}")


def test_invalid_status_returns_422():
    ticket_data = {
        "title": "Test invalid status",
        "description": "This ticket is used for invalid status test.",
        "category": "Other",
        "priority": "medium",
        "requester_name": "Invalid Status User",
        "assigned_to": "Support Team"
    }

    create_response = client.post("/tickets", json=ticket_data)
    assert create_response.status_code == 200

    ticket_id = create_response.json()["id"]

    update_response = client.patch(
        f"/tickets/{ticket_id}/status",
        json={"status": "banana"}
    )

    assert update_response.status_code == 422

    # Clean up test data
    client.delete(f"/tickets/{ticket_id}")


def test_delete_ticket():
    ticket_data = {
        "title": "Test delete ticket",
        "description": "This ticket will be deleted.",
        "category": "Other",
        "priority": "low",
        "requester_name": "Delete Test User",
        "assigned_to": "Support Team"
    }

    create_response = client.post("/tickets", json=ticket_data)
    assert create_response.status_code == 200

    ticket_id = create_response.json()["id"]

    delete_response = client.delete(f"/tickets/{ticket_id}")

    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "Ticket deleted successfully"
    assert delete_response.json()["deleted_ticket_id"] == ticket_id

    get_response = client.get(f"/tickets/{ticket_id}")
    assert get_response.status_code == 404