from indicators.https import check_https


def test_https_url():
    assert check_https("https://example.com") is True


def test_http_url():
    assert check_https("http://example.com") is False