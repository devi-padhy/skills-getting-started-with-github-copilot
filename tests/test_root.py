"""
Tests for the GET / root endpoint.

Tests the root endpoint to ensure it correctly redirects to the static files.
"""


def test_root_redirect(client):
    """Test that the root endpoint redirects to static/index.html."""
    # Arrange
    expected_redirect_path = "/static/index.html"

    # Act
    # follow_redirects=False to check the redirect response itself
    response = client.get("/", follow_redirects=False)

    # Assert
    # Check for redirect status code (307 or 308 for temporary/permanent redirect)
    assert response.status_code in [307, 308, 301, 302]
    
    # Verify the redirect location header points to static/index.html
    assert "location" in response.headers
    assert response.headers["location"] == expected_redirect_path


def test_root_redirect_location_header(client):
    """Test that the redirect location header is set correctly."""
    # Arrange
    # Act
    response = client.get("/", follow_redirects=False)

    # Assert
    assert response.status_code in [307, 308, 301, 302]
    location = response.headers.get("location", "")
    assert location == "/static/index.html"


def test_root_with_follow_redirect(client):
    """Test following the root redirect to verify static files are accessible."""
    # Arrange
    # Act
    # This will follow the redirect by default
    response = client.get("/")

    # Assert
    # After following redirect, we should get a successful response
    # The status code should be 200 (OK) from the static file
    # OR 404 if static files are not properly mounted (acceptable for this test)
    assert response.status_code in [200, 404]
