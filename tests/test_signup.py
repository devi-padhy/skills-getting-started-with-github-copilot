"""
Tests for the POST /activities/{activity_name}/signup endpoint.

Tests the signup functionality including success cases, validation,
and error handling for duplicate signups and non-existent activities.
"""


def test_signup_success(client):
    """Test successful signup for a new student."""
    # Arrange
    activity_name = "Chess Club"
    email = "newstudent@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert email in data["message"]
    assert activity_name in data["message"]
    
    # Verify the student was actually added to the activity
    activities_response = client.get("/activities")
    activities = activities_response.json()
    assert email in activities[activity_name]["participants"]


def test_signup_duplicate_email(client):
    """Test that duplicate signup for same student returns 400 error."""
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"  # Already signed up for Chess Club
    
    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "already signed up" in data["detail"].lower()


def test_signup_nonexistent_activity(client):
    """Test that signup for non-existent activity returns 404 error."""
    # Arrange
    activity_name = "Fake Activity"
    email = "student@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
    assert "not found" in data["detail"].lower()


def test_signup_missing_email_parameter(client):
    """Test that signup without email parameter returns validation error."""
    # Arrange
    activity_name = "Chess Club"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup"
    )

    # Assert
    # FastAPI returns 422 for missing required query parameters
    assert response.status_code == 422
    data = response.json()
    assert "detail" in data


def test_signup_multiple_activities_same_student(client):
    """Test that a student can sign up for multiple different activities."""
    # Arrange
    student_email = "multiactivity@mergington.edu"
    activity1 = "Chess Club"
    activity2 = "Programming Class"

    # Act
    response1 = client.post(
        f"/activities/{activity1}/signup",
        params={"email": student_email}
    )
    response2 = client.post(
        f"/activities/{activity2}/signup",
        params={"email": student_email}
    )

    # Assert
    assert response1.status_code == 200
    assert response2.status_code == 200
    
    # Verify student is in both activities
    activities_response = client.get("/activities")
    activities = activities_response.json()
    assert student_email in activities[activity1]["participants"]
    assert student_email in activities[activity2]["participants"]
