from urllib.parse import urlsplit


def normalise_url(url):
    url = url.strip()

    if not url:
        return ""

    if not urlsplit(url).scheme and not url.startswith("//"):
        url = "https://" + url
    elif url.startswith("//"):
        url = "https:" + url

    return url
