from utils.url_validator import normalise_url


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
