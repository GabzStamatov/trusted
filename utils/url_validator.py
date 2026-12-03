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


def resolve_public_ips(url):
    try:
        hostname = urlsplit(url).hostname

        if not hostname:
            return []

        addresses = socket.getaddrinfo(
            hostname,
            None,
            type=socket.SOCK_STREAM,
        )

        public_ips = []

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])

            if not ip.is_global or ip.is_multicast or ip.is_reserved:
                return []

            if str(ip) not in public_ips:
                public_ips.append(str(ip))

        return public_ips

    except (OSError, ValueError):
        return []


def is_public_destination(url):
    return bool(resolve_public_ips(url))
