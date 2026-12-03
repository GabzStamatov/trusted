from app import app


def test_homepage():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Trusted" in response.data


def test_valid_scan(monkeypatch):
    monkeypatch.setattr(
        "app.is_public_destination",
        lambda url: True,
    )

    client = app.test_client()

    response = client.post(
        "/scan",
        data={"url": "google.com"},
    )

    assert response.status_code == 200
    assert b"https://google.com" in response.data
    assert b"URL validation successful" in response.data


def test_invalid_scan():
    client = app.test_client()

    response = client.post(
        "/scan",
        data={"url": "hello"},
    )

    assert response.status_code == 400
    assert b"Invalid URL" in response.data


def test_blocked_destination():
    client = app.test_client()

    response = client.post(
        "/scan",
        data={"url": "http://127.0.0.1"},
    )

    assert response.status_code == 400
    assert b"Destination is not permitted" in response.data


def test_empty_scan():
    client = app.test_client()

    response = client.post(
        "/scan",
        data={"url": ""},
    )

    assert response.status_code == 400
