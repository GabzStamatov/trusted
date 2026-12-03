from urllib.parse import urlsplit


def check_https(url):
    parsed_url = urlsplit(url)

    return parsed_url.scheme == "https"