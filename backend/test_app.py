import pytest
from app import app


@pytest.fixture
def client():
    """
    A pytest fixture that provides a test client for the app.
    This allows us to make 'fake' requests without running the server.
    """
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


# TEST 1: Does the main endpoint work
def test_hello_world_status_code(client):
    """Test that the root URL returns a 200 OK status."""
    response = client.get("/")
    assert response.status_code == 200


def test_hello_world_content(client):
    """Test that the root URL returns the expected HTML."""
    response = client.get("/")
    assert b"<p>Hello, World!</p>" in response.data


# TEST 2: Configuration & Security
def test_secret_key_is_set():
    """Ensure a SECRET_KEY is actually loaded."""
    assert app.config["SECRET_KEY"] is not None
    assert len(app.config["SECRET_KEY"]) > 0


def test_debug_mode_config():
    """Test that we can read the debug config."""
    assert "DEBUG" in app.config


# TEST 3: Handling Non-Existent Routes (404)
def test_404_page(client):
    """Test that a random URL returns a 404 error."""
    response = client.get("/this-page-does-not-exist")
    assert response.status_code == 404


# TEST 4: Content Type Check
def test_content_type(client):
    """Ensure the server is returning HTML for now."""
    response = client.get("/")
    assert "text/html" in response.content_type
