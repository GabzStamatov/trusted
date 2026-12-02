from urllib.parse import urlsplit


def normalise_url(url): # Formats the submitted URL.
    url = url.strip()

    if not url:
        return ""

    if not urlsplit(url).scheme and not url.startswith("//"):
        url = "https://" + url
    elif url.startswith("//"):
        url = "https:" + url

    return url


def validate_url(url): # Checks if the formatted URL meets our preliminary requirements.
    try:
        parsed_url = urlsplit(url)

        if parsed_url.scheme not in ("http", "https"):
            return False

        if not parsed_url.hostname:
            return False

        if "." not in parsed_url.hostname:
            return False

        if any(character.isspace() for character in url):
            return False

        if parsed_url.username or parsed_url.password:
            return False

        if parsed_url.port not in (None, 80, 443):
            return False

        return True

    except ValueError:
        return False