from indicators.tls import check_tls


def test_valid_certificate():
    result = {"certificate_valid": True}

    assert check_tls(result) is True


def test_invalid_certificate():
    result = {"certificate_valid": False}

    assert check_tls(result) is False


def test_unknown_certificate():
    result = {"certificate_valid": None}

    assert check_tls(result) is None


def test_no_network_result():
    assert check_tls(None) is None
