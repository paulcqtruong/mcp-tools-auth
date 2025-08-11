# test_mcp.py

from fastapi.testclient import TestClient
from server import app  # ensure 'server.py' is the filename above

client = TestClient(app)

def test_create_issue_allowed():
    response = client.post(
        "/tools/create_issue",
        headers={"Authorization": "Bearer token123"}
    )
    assert response.status_code == 200
    assert response.json() == {"result": "Issue created!"}

def test_create_issue_forbidden():
    response = client.post(
        "/tools/create_issue",
        headers={"Authorization": "Bearer token_read_only"}
    )
    assert response.status_code == 403

def test_get_status_allowed():
    response = client.get(
        "/tools/get_status",
        headers={"Authorization": "Bearer token123"}
    )
    assert response.status_code == 200
    assert response.json() == {"status": "All good"}

    response = client.get(
        "/tools/get_status",
        headers={"Authorization": "Bearer token_read_only"}
    )
    assert response.status_code == 200

def test_get_status_unauthorized():
    response = client.get("/tools/get_status")
    assert response.status_code == 401

if __name__ == "__main__":
    test_create_issue_allowed()
    print("Create issue allowed test passed! ✅")
    test_create_issue_forbidden()
    print("Create issue forbidden test passed! ✅")
    test_get_status_allowed()
    print("Get status allowed test passed! ✅")
    test_get_status_unauthorized()
    print("Get status unauthorized test passed! ✅")

