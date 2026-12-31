def test_root_redirects_to_web_app(client):
    response = client.get("/", follow_redirects=False)

    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_activity_details(client, activity_data):
    response = client.get("/activities")

    assert response.status_code == 200
    assert response.json() == activity_data


def test_signup_adds_participant_to_requested_activity(client):
    response = client.post(
        "/activities/Chess%20Club/signup", params={"email": "new+student@example.com"}
    )

    assert response.status_code == 200
    activities = client.get("/activities").json()
    assert activities["Chess Club"]["participants"] == [
        "existing@example.com",
        "new+student@example.com",
    ]
    assert activities["Art Club"]["participants"] == []


def test_duplicate_signup_is_rejected_without_changing_participants(client):
    response = client.post(
        "/activities/Chess%20Club/signup", params={"email": "existing@example.com"}
    )

    assert response.status_code == 400
    assert client.get("/activities").json()["Chess Club"]["participants"] == [
        "existing@example.com"
    ]


def test_signup_for_unknown_activity_is_rejected(client, activity_data):
    original = deepcopy(activity_data)
    response = client.post(
        "/activities/Missing/signup", params={"email": "new@example.com"}
    )

    assert response.status_code == 404
    assert client.get("/activities").json() == original


def test_signup_requires_email(client):
    response = client.post("/activities/Chess%20Club/signup")

    assert response.status_code == 422
    assert client.get("/activities").json()["Chess Club"]["participants"] == [
        "existing@example.com"
    ]


def test_unregister_requires_email(client):
    response = client.delete("/activities/Chess%20Club/unregister")

    assert response.status_code == 422
    assert client.get("/activities").json()["Chess Club"]["participants"] == [
        "existing@example.com"
    ]
from copy import deepcopy


