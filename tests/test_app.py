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

    monkeypatch.setattr(
        "app.fetch_headers",
        lambda url: {
            "certificate_valid": True,
            "status_code": 200,
            "headers": {},
        },
    )

    client = app.test_client()

    response = client.post(
        "/scan",
        data={"url": "google.com"},
    )

    assert response.status_code == 200
    assert b"https://google.com" in response.data
    assert b"Security Indicators" in response.data
    assert b"An HTTPS request was completed successfully." in response.data
    assert b"The website's certificate passed verification." in response.data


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


def test_invalid_certificate_scan(monkeypatch):
    monkeypatch.setattr(
        "app.is_public_destination",
        lambda url: True,
    )

    monkeypatch.setattr(
        "app.fetch_headers",
        lambda url: {
            "certificate_valid": False,
            "status_code": None,
            "headers": {},
        },
    )

    client = app.test_client()

    response = client.post(
        "/scan",
        data={"url": "https://example.com"},
    )

    assert response.status_code == 200
    assert b"Not confirmed" in response.data
    assert b"The website's certificate failed verification." in response.data


def test_http_scan(monkeypatch):
    monkeypatch.setattr(
        "app.is_public_destination",
        lambda url: True,
    )

    monkeypatch.setattr(
        "app.fetch_headers",
        lambda url: {
            "certificate_valid": None,
            "status_code": 200,
            "headers": {},
        },
    )

    client = app.test_client()

    response = client.post(
        "/scan",
        data={"url": "http://example.com"},
    )

    assert response.status_code == 200
    assert b"The submitted URL uses HTTP instead of HTTPS." in response.data
    assert b"Not applicable" in response.data


def test_network_failure_scan(monkeypatch):
    monkeypatch.setattr(
        "app.is_public_destination",
        lambda url: True,
    )

    monkeypatch.setattr(
        "app.fetch_headers",
        lambda url: {
            "certificate_valid": None,
            "status_code": None,
            "headers": {},
        },
    )

    client = app.test_client()

    response = client.post(
        "/scan",
        data={"url": "https://example.com"},
    )

    assert response.status_code == 200
    assert b"A successful HTTPS request could not be confirmed." in response.data
    assert (
        b"The website's certificate validity could not be determined." in response.data
    )
