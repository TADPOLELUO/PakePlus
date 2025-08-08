import pytest
import json
from ..app import app  # Import the Flask app instance from the parent directory

# Pytest fixture to create a test client for our app
@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_generate_profile_success(client, mocker):
    """
    Test the /generate-profile endpoint for a successful response.
    Mocks the call to the Gemini API.
    """
    # Arrange: Mock the AI function to return a predictable response
    mock_response = "This is a mocked AI pet profile."
    mocker.patch(
        'PetYou.app.generate_pet_profile_from_gemini',
        return_value=mock_response
    )

    # Act: Send a POST request to the endpoint
    pet_data = {
        "name": "Fido",
        "breed": "Golden Retriever",
        "age": "5 years",
        "personality": "loyal and friendly"
    }
    response = client.post('/generate-profile', data=json.dumps(pet_data), content_type='application/json')

    # Assert: Check the response
    assert response.status_code == 200
    response_data = response.get_json()
    assert response_data['profile'] == mock_response

def test_generate_profile_no_name(client):
    """
    Test the /generate-profile endpoint to ensure it handles missing 'name' field.
    """
    # Arrange: Prepare data without the required 'name' field
    pet_data = {
        "breed": "Siamese",
        "age": "2 years"
    }

    # Act: Send the request
    response = client.post('/generate-profile', data=json.dumps(pet_data), content_type='application/json')

    # Assert: Check for the expected error response
    assert response.status_code == 400
    response_data = response.get_json()
    assert 'error' in response_data
    assert "A JSON body with a 'name' field is required" in response_data['error']

def test_generate_profile_no_data(client):
    """
    Test the /generate-profile endpoint to ensure it handles empty requests.
    """
    # Act
    response = client.post('/generate-profile', data=json.dumps({}), content_type='application/json')

    # Assert
    assert response.status_code == 400
    response_data = response.get_json()
    assert "A JSON body with a 'name' field is required" in response_data['error']
