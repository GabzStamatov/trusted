from unittest.mock import Mock

from utils.network import fetch_headers

import ssl


def test_blocked_destination(monkeypatch):
    monkeypatch.setattr(
        "utils.network.resolve_public_ips",
        lambda url: [],
    )

    connection = Mock()

    monkeypatch.setattr(
        "utils.network.socket.create_connection",
        connection,
    )

    result = fetch_headers("https://127.0.0.1")

    assert result is None
    connection.assert_not_called()


def test_connection_timeout(monkeypatch):
    monkeypatch.setattr(
        "utils.network.resolve_public_ips",
        lambda url: ["93.184.216.34"],
    )

    def mock_connection(*args, **kwargs):
        raise TimeoutError("Connection timed out")

    monkeypatch.setattr(
        "utils.network.socket.create_connection",
        mock_connection,
    )

    result = fetch_headers("https://example.com")

    assert result["certificate_valid"] is None
    assert result["status_code"] is None
    assert result["headers"] == {}
    
def test_successful_https_connection(monkeypatch):
    monkeypatch.setattr(
        "utils.network.resolve_public_ips",
        lambda url: ["93.184.216.34"],
    )

    monkeypatch.setattr(
        "utils.network.socket.create_connection",
        Mock(),
    )

    monkeypatch.setattr(
        "utils.network.ssl.create_default_context",
        Mock(),
    )

    connection = Mock()
    connection.getresponse.return_value.status = 200
    connection.getresponse.return_value.getheaders.return_value = [
        ("Content-Type", "text/html"),
    ]

    monkeypatch.setattr(
        "utils.network.http.client.HTTPConnection",
        lambda *args, **kwargs: connection,
    )

    result = fetch_headers("https://example.com")

    assert result["certificate_valid"] is True
    assert result["status_code"] == 200
    assert result["headers"]["content-type"] == "text/html"
    
def test_successful_https_connection(monkeypatch):
    monkeypatch.setattr(
        "utils.network.resolve_public_ips",
        lambda url: ["93.184.216.34"],
    )

    monkeypatch.setattr(
        "utils.network.socket.create_connection",
        Mock(),
    )

    monkeypatch.setattr(
        "utils.network.ssl.create_default_context",
        Mock(),
    )

    connection = Mock()
    connection.getresponse.return_value.status = 200
    connection.getresponse.return_value.getheaders.return_value = [
        ("Content-Type", "text/html"),
    ]

    monkeypatch.setattr(
        "utils.network.http.client.HTTPConnection",
        lambda *args, **kwargs: connection,
    )

    result = fetch_headers("https://example.com")

    assert result["certificate_valid"] is True
    assert result["status_code"] == 200
    assert result["headers"]["content-type"] == "text/html"
    
def test_certificate_verification_failure(monkeypatch):
    monkeypatch.setattr(
        "utils.network.resolve_public_ips",
        lambda url: ["93.184.216.34"],
    )

    monkeypatch.setattr(
        "utils.network.socket.create_connection",
        Mock(),
    )

    context = Mock()
    context.wrap_socket.side_effect = ssl.SSLCertVerificationError(
        "Certificate verification failed"
    )

    monkeypatch.setattr(
        "utils.network.ssl.create_default_context",
        lambda **kwargs: context,
    )

    result = fetch_headers("https://example.com")

    assert result["certificate_valid"] is False
    assert result["status_code"] is None
    assert result["headers"] == {}
    
def test_request_failure_after_tls_verification(monkeypatch):
    monkeypatch.setattr(
        "utils.network.resolve_public_ips",
        lambda url: ["93.184.216.34"],
    )

    monkeypatch.setattr(
        "utils.network.socket.create_connection",
        Mock(),
    )

    monkeypatch.setattr(
        "utils.network.ssl.create_default_context",
        Mock(),
    )

    connection = Mock()
    connection.request.side_effect = TimeoutError(
        "Request timed out"
    )

    monkeypatch.setattr(
        "utils.network.http.client.HTTPConnection",
        lambda *args, **kwargs: connection,
    )

    result = fetch_headers("https://example.com")

    assert result["certificate_valid"] is True
    assert result["status_code"] is None
    assert result["headers"] == {}
