def test_contact_submit_success(client) -> None:
    payload = {
        "name": "Alex Doe",
        "email": "alex@example.com",
        "subject": "Inquiry",
        "message": "This is a sample message for support.",
    }
    response = client.post("/api/contact", json=payload)
    assert response.status_code == 202
    assert response.json()["message"] == "Your message has been received."
