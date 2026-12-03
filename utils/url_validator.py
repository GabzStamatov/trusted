import ipaddress
import socket
from urllib.parse import urlsplit


def normalise_url(url):  # Formats the submitted URL.
    url = url.strip()

    if not url:
        return ""

    if not urlsplit(url).scheme and not url.startswith("//"):
        url = "https://" + url
    elif url.startswith("//"):
        url = "https:" + url

    return url


def validate_url(
    url,
):  # Checks if the formatted URL meets our preliminary requirements.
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


def is_public_destination(url):
    try:
        hostname = urlsplit(url).hostname

        if not hostname:
            return False

        addresses = socket.getaddrinfo(
            hostname,
            None,
            type=socket.SOCK_STREAM,
        )

        if not addresses:
            return False

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])

            if not ip.is_global or ip.is_multicast:
                return False

        return True

    except (OSError, ValueError):
        return False
