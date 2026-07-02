from fastapi.testclient import TestClient

from src.app import app, activities


def test_unregister_participant_removes_email():
    original_participants = activities["Chess Club"]["participants"].copy()

    try:
        with TestClient(app) as client:
            response = client.delete(
                "/activities/Chess Club/unregister?email=michael@mergington.edu"
            )

        assert response.status_code == 200
        assert "michael@mergington.edu" not in activities["Chess Club"]["participants"]
        assert "Unregistered" in response.json()["message"]
    finally:
        activities["Chess Club"]["participants"] = original_participants
