import pytest
from app.main import app
from app.database import Base, engine

@pytest.fixture
def client():
    # Setup testing database
    Base.metadata.create_all(bind=engine)
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
    # Teardown
    Base.metadata.drop_all(bind=engine)

def test_submit_feedback_success(client):
    response = client.post('/api/feedback', json={
        "text": "This app is absolutely amazing, very good work!"
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data["category"] == "Praise"
    assert data["sentiment"] == "Positive"
    assert data["status"] == "New"
    assert "id" in data

def test_submit_feedback_validation_error(client):
    # Too short text should fail Pydantic validation
    response = client.post('/api/feedback', json={
        "text": "Too short"
    })
    assert response.status_code == 422
    data = response.get_json()
    assert "error" in data
    assert "details" in data

def test_get_feedback(client):
    # Insert one
    client.post('/api/feedback', json={"text": "A general chunk of text here."})
    # Fetch
    response = client.get('/api/feedback')
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 1
    assert data[0]["category"] == "General Feedback"

def test_update_status(client):
    # Insert one
    res1 = client.post('/api/feedback', json={"text": "A general chunk of text here."})
    f_id = res1.get_json()["id"]
    
    # Update status
    res2 = client.patch(f"/api/feedback/{f_id}/status", json={"status": "Resolved"})
    assert res2.status_code == 200
    
    # Verify update
    data = res2.get_json()
    assert data["status"] == "Resolved"
