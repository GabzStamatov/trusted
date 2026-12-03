from urllib.parse import urlsplit


def check_https(url, network_result):
    parsed_url = urlsplit(url)

    if parsed_url.scheme != "https":
        return False

    if network_result is None:
        return None

    return True