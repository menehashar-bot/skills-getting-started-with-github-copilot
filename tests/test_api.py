from fastapi.testclient import TestClient

from src.app import app, activities


def test_root_redirects_to_static_index():
    with TestClient(app) as client:
        response = client.get("/", follow_redirects=False)

    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_activity_list():
    with TestClient(app) as client:
        response = client.get("/activities")

    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, dict)
    assert "Chess Club" in body
    assert "Programming Class" in body


def test_signup_for_activity_adds_participant():
    activity_name = "Chess Club"
    email = "newstudent@mergington.edu"
    original_participants = activities[activity_name]["participants"].copy()

    try:
        with TestClient(app) as client:
            response = client.post(
                f"/activities/{activity_name}/signup?email={email}"
            )

        assert response.status_code == 200
        assert email in activities[activity_name]["participants"]
        assert response.json() == {"message": f"Signed up {email} for {activity_name}"}
    finally:
        activities[activity_name]["participants"] = original_participants


def test_signup_for_existing_participant_returns_400():
    activity_name = "Chess Club"
    email = "michael@mergington.edu"

    with TestClient(app) as client:
        response = client.post(
            f"/activities/{activity_name}/signup?email={email}"
        )

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"


def test_signup_for_unknown_activity_returns_404():
    with TestClient(app) as client:
        response = client.post(
            "/activities/Unknown Club/signup?email=test@mergington.edu"
        )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
