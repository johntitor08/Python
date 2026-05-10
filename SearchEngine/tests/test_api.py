from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_search_endpoint():
    query = {"q": "a"}  # searching a letter
    response = client.get("/search", params=query)
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0  # since we're returning all matches

    for item in data:
        assert query["q"].lower() in item["text"].lower()
        print(f"Score: {item['score']:.4f} | Text: {item['text']}")
