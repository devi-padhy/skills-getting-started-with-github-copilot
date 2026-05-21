"""
Tests for the GET /activities endpoint.

Tests the activities listing functionality to ensure all activities
are returned with correct data structure and content.
"""


def test_get_all_activities(client):
    """Test that all activities are returned with correct structure."""
    # Arrange
    expected_activity_count = 9
    expected_activity_names = [
        "Chess Club", "Programming Class", "Gym Class", "Basketball Team",
        "Soccer Club", "Art Studio", "Music Band", "Debate Club", "Science Club"
    ]

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    activities = response.json()
    assert isinstance(activities, dict)
    assert len(activities) == expected_activity_count
    assert set(activities.keys()) == set(expected_activity_names)


def test_activities_have_required_fields(client):
    """Test that each activity has the required fields."""
    # Arrange
    required_fields = {"description", "schedule", "max_participants", "participants"}

    # Act
    response = client.get("/activities")
    activities = response.json()

    # Assert
    assert response.status_code == 200
    for activity_name, activity_data in activities.items():
        assert isinstance(activity_data, dict), f"{activity_name} should be a dict"
        assert set(activity_data.keys()) == required_fields, \
            f"{activity_name} missing or has extra fields. Expected: {required_fields}, Got: {set(activity_data.keys())}"
        
        # Verify field types
        assert isinstance(activity_data["description"], str), \
            f"{activity_name} description should be a string"
        assert isinstance(activity_data["schedule"], str), \
            f"{activity_name} schedule should be a string"
        assert isinstance(activity_data["max_participants"], int), \
            f"{activity_name} max_participants should be an integer"
        assert isinstance(activity_data["participants"], list), \
            f"{activity_name} participants should be a list"


def test_activities_have_participants(client):
    """Test that participants are returned as a list of emails."""
    # Arrange
    # Act
    response = client.get("/activities")
    activities = response.json()

    # Assert
    assert response.status_code == 200
    for activity_name, activity_data in activities.items():
        participants = activity_data["participants"]
        assert len(participants) > 0, f"{activity_name} should have at least one participant"
        for participant_email in participants:
            assert isinstance(participant_email, str), \
                f"{activity_name} participant should be a string (email)"
            assert "@" in participant_email, \
                f"{activity_name} participant should be a valid email format"
