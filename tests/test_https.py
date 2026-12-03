from indicators.https import check_https


def test_https_url():
    result = {"status_code": 200, "headers": {}}

    assert check_https("https://example.com", result) is True


def test_http_url():
    assert check_https("http://example.com", None) is False


def test_https_connection_failure():
    assert check_https("https://example.com", None) is None
    
def test_https_invalid_certificate():
    result = {
        "certificate_valid": False,
        "status_code": None,
        "headers": {},
    }

    assert check_https("https://example.com", result) is None