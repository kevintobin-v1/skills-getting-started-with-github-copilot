from fastapi.testclient import TestClient

from src.app import app, activities

client = TestClient(app)


def test_student_can_unregister_from_an_activity():
    activity_name = "Chess Club"
    email = "withdrawal-test@mergington.edu"

    if email in activities[activity_name]["participants"]:
        activities[activity_name]["participants"].remove(email)

    signup_response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )
    assert signup_response.status_code == 200
    assert email in activities[activity_name]["participants"]

    delete_response = client.delete(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )
    assert delete_response.status_code == 200
    assert email not in activities[activity_name]["participants"]
