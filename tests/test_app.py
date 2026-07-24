from fastapi.testclient import TestClient

from src.app import app, activities


def test_unregister_participant():
    client = TestClient(app)
    activity_name = "Chess Club"
    participant = "michael@mergington.edu"
    original_participants = activities[activity_name]["participants"][:]

    try:
        response = client.delete(f"/activities/{activity_name}/signup?email={participant}")

        assert response.status_code == 200
        assert response.json()["message"] == f"Unregistered {participant} from {activity_name}"
        assert participant not in activities[activity_name]["participants"]
    finally:
        activities[activity_name]["participants"] = original_participants
