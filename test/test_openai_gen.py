import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, Mock
from src.main import app

client = TestClient(app)

def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/openai/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "OpenAI Synonyms Generator"}

@patch("src.openai_gen.router.get_openai_service")
def test_generate_synonyms_success(mock_get_service):
    """Test successful synonym generation"""
    # Create a mock service instance
    mock_service = Mock()
    expected_synonyms = [
        "Software Engineer",
        "Backend Developer", 
        "Application Developer",
        "Systems Engineer",
        "Programmer",
        "Coding Specialist"
    ]
    mock_service.generate_synonyms.return_value = expected_synonyms
    mock_get_service.return_value = mock_service

    # Make the request to the endpoint
    response = client.post("/openai/generate-synonyms", json={"job_input": "Software Developer"})

    # Assert the response
    assert response.status_code == 200
    assert response.json() == {"synonyms": expected_synonyms}
    # Verify that the mocked service was called correctly
    mock_service.generate_synonyms.assert_called_once_with("Software Developer")

@patch("src.openai_gen.router.get_openai_service")
def test_generate_synonyms_api_error(mock_get_service):
    """Test synonym generation when the service raises an exception"""
    # Create a mock service that raises an exception
    mock_service = Mock()
    error_message = "OpenAI API is unavailable"
    mock_service.generate_synonyms.side_effect = Exception(error_message)
    mock_get_service.return_value = mock_service

    # Make the request to the endpoint
    response = client.post("/openai/generate-synonyms", json={"job_input": "Data Scientist"})

    # Assert the response
    assert response.status_code == 500
    assert "Failed to generate synonyms" in response.json()["detail"]
    assert error_message in response.json()["detail"]
    # Verify that the mocked service was called correctly
    mock_service.generate_synonyms.assert_called_once_with("Data Scientist")

def test_generate_synonyms_invalid_input():
    """Test synonym generation with invalid input (e.g., missing field)"""
    response = client.post("/openai/generate-synonyms", json={"wrong_field": "Software Developer"})
    
    # FastAPI should return a 422 Unprocessable Entity error
    assert response.status_code == 422
    assert "field required" in response.text.lower()
