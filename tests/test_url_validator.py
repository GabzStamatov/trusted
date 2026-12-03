import socket

from utils.url_validator import (
    is_public_destination,
    normalise_url,
    validate_url,
)


def test_url_without_scheme():
    assert normalise_url("google.com") == "https://google.com"


def test_https_url():
    assert normalise_url("https://google.com") == "https://google.com"


def test_http_url():
    assert normalise_url("http://google.com") == "http://google.com"


def test_url_with_whitespace():
    assert normalise_url("  google.com  ") == "https://google.com"


def test_empty_url():
    assert normalise_url("") == ""


def test_protocol_relative_url():
    assert normalise_url("//google.com") == "https://google.com"


def test_valid_https_url():
    assert validate_url("https://google.com") is True


def test_valid_http_url():
    assert validate_url("http://google.com") is True


def test_invalid_scheme():
    assert validate_url("ftp://google.com") is False


def test_missing_hostname():
    assert validate_url("https://") is False


def test_invalid_hostname():
    assert validate_url("https://hello") is False


def test_empty_input():
    assert validate_url("") is False


def test_url_with_credentials():
    assert validate_url("https://google.com@example.com") is False


def test_invalid_port():
    assert validate_url("https://google.com:8080") is False


def test_url_with_spaces():
    assert validate_url("https://google .com") is False


def test_malformed_port():
    assert validate_url("https://google.com:abc") is False


def test_loopback_address():
    assert is_public_destination("http://127.0.0.1") is False


def test_private_address():
    assert is_public_destination("http://192.168.1.1") is False


def test_private_network():
    assert is_public_destination("http://10.0.0.1") is False


def test_link_local_address():
    assert is_public_destination("http://169.254.169.254") is False


def test_unspecified_address():
    assert is_public_destination("http://0.0.0.0") is False


def test_ipv6_loopback():
    assert is_public_destination("http://[::1]") is False


def test_public_address():
    assert is_public_destination("https://8.8.8.8") is True


def test_dns_failure(monkeypatch):
    def mock_getaddrinfo(*args, **kwargs):
        raise socket.gaierror("DNS resolution failed")

    monkeypatch.setattr(socket, "getaddrinfo", mock_getaddrinfo)

    assert is_public_destination("https://example.com") is False
