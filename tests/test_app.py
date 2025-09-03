import pytest
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"ACEest Fitness Tracker" in response.data

def test_add_workout_success(client):
    response = client.post('/', data={'workout': 'Running', 'duration': '30'}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Running - 30 minutes" in response.data

def test_add_workout_invalid_duration(client):
    response = client.post('/', data={'workout': 'Cycling', 'duration': 'abc'})
    assert response.status_code == 400
    assert b"Duration must be a number." in response.data

def test_add_workout_missing_fields(client):
    response = client.post('/', data={'workout': '', 'duration': ''})
    assert response.status_code == 400
    assert b"Please provide both workout and duration." in response.data
