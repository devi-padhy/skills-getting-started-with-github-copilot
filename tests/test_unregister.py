"""
Tests for the POST /activities/{activity_name}/unregister endpoint.

Tests the unregister functionality including success cases, validation,
and error handling for students not registered and non-existent activities.
"""


def test_unregister_success(client):
    """Test successful unregister from an activity."""
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"  # Already signed up
    
    # Verify student is signed up initially
    activities_response = client.get("/activities")
    activities = activities_response.json()
    assert email in activities[activity_name]["participants"]

    # Act
    response = client.post(
        f"/activities/{activity_name}/unregister",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert email in data["message"]
    assert activity_name in data["message"]
    
    # Verify the student was actually removed from the activity
    activities_response = client.get("/activities")
    activities = activities_response.json()
    assert email not in activities[activity_name]["participants"]


def test_unregister_not_registered(client):
    """Test that unregistering a student not signed up returns 400 error."""
    # Arrange
    activity_name = "Chess Club"
    email = "notsigned@mergington.edu"  # Not signed up for anything

    # Act
    response = client.post(
        f"/activities/{activity_name}/unregister",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "not registered" in data["detail"].lower()


def test_unregister_nonexistent_activity(client):
    """Test that unregister from non-existent activity returns 404 error."""
    # Arrange
    activity_name = "Fake Activity"
    email = "student@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{activity_name}/unregister",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
    assert "not found" in data["detail"].lower()


def test_unregister_missing_email_parameter(client):
    """Test that unregister without email parameter returns validation error."""
    # Arrange
    activity_name = "Chess Club"

    # Act
    response = client.post(
        f"/activities/{activity_name}/unregister"
    )

    # Assert
    # FastAPI returns 422 for missing required query parameters
    assert response.status_code == 422
    data = response.json()
    assert "detail" in data


def test_signup_then_unregister(client):
    """Test the full flow: sign up then unregister from an activity."""
    # Arrange
    activity_name = "Art Studio"
    email = "flowtest@mergington.edu"
    
    # Act - Sign up
    signup_response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )

    # Assert signup succeeded
    assert signup_response.status_code == 200
    activities_response = client.get("/activities")
    activities = activities_response.json()
    assert email in activities[activity_name]["participants"]

    # Act - Unregister
    unregister_response = client.post(
        f"/activities/{activity_name}/unregister",
        params={"email": email}
    )

    # Assert unregister succeeded and student removed
    assert unregister_response.status_code == 200
    activities_response = client.get("/activities")
    activities = activities_response.json()
    assert email not in activities[activity_name]["participants"]
