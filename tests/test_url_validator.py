from utils.url_validator import normalise_url, validate_url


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
