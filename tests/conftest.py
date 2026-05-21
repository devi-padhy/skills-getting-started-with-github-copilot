"""
Pytest configuration and fixtures for FastAPI tests.

Provides:
- `client`: TestClient instance for making HTTP requests
- Automatic state reset before each test to ensure test isolation
"""

import pytest
from fastapi.testclient import TestClient
from src.app import app, activities
import copy


# Store the initial state of activities for reset
INITIAL_ACTIVITIES = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    },
    "Basketball Team": {
        "description": "Competitive basketball team for matches and tournaments",
        "schedule": "Mondays and Wednesdays, 4:00 PM - 5:30 PM",
        "max_participants": 15,
        "participants": ["james@mergington.edu", "alex@mergington.edu"]
    },
    "Soccer Club": {
        "description": "Soccer practice and intramural games",
        "schedule": "Tuesdays and Fridays, 3:45 PM - 5:15 PM",
        "max_participants": 18,
        "participants": ["lucas@mergington.edu", "noah@mergington.edu"]
    },
    "Art Studio": {
        "description": "Painting, drawing, and visual art techniques",
        "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 16,
        "participants": ["ava@mergington.edu", "isabella@mergington.edu"]
    },
    "Music Band": {
        "description": "Learn instruments and perform in band concerts",
        "schedule": "Thursdays, 3:30 PM - 4:45 PM",
        "max_participants": 25,
        "participants": ["liam@mergington.edu", "mia@mergington.edu"]
    },
    "Debate Club": {
        "description": "Develop public speaking and critical thinking skills through debate competitions",
        "schedule": "Mondays and Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 14,
        "participants": ["ethan@mergington.edu", "charlotte@mergington.edu"]
    },
    "Science Club": {
        "description": "Hands-on science experiments and STEM projects",
        "schedule": "Wednesdays, 4:00 PM - 5:30 PM",
        "max_participants": 20,
        "participants": ["lucas@mergington.edu", "amelia@mergington.edu"]
    }
}


@pytest.fixture(autouse=True)
def reset_activities():
    """
    Automatically reset the in-memory activities dictionary before each test.
    This ensures test isolation - each test starts with a clean slate.
    """
    # Reset activities to initial state before each test
    activities.clear()
    activities.update(copy.deepcopy(INITIAL_ACTIVITIES))
    yield
    # Cleanup after test (optional, but good practice)
    activities.clear()
    activities.update(copy.deepcopy(INITIAL_ACTIVITIES))


@pytest.fixture
def client():
    """
    Provides a FastAPI TestClient for making HTTP requests to the app.
    """
    return TestClient(app)
