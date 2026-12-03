import http.client
import socket
import ssl
from urllib.parse import urlsplit

import certifi

from utils.url_validator import resolve_public_ips, validate_url

TIMEOUT = 5


def fetch_headers(url):
    if not validate_url(url):
        return None

    public_ips = resolve_public_ips(url)

    if not public_ips:
        return None

    parsed_url = urlsplit(url)

    hostname = parsed_url.hostname
    ip = public_ips[0]
    scheme = parsed_url.scheme
    port = parsed_url.port or (443 if scheme == "https" else 80)

    path = parsed_url.path or "/"

    if parsed_url.query:
        path += "?" + parsed_url.query

    connection = None
    raw_socket = None
    certificate_valid = None

    try:
        raw_socket = socket.create_connection( # Runs, it establishes a TCP connection.
            (ip, port),
            timeout=TIMEOUT,
        )

        connection = http.client.HTTPConnection(
            hostname,
            port,
            timeout=TIMEOUT,
        )

        if scheme == "https":
            context = ssl.create_default_context(
                cafile=certifi.where(),
                
            )

            connection.sock = context.wrap_socket(
                raw_socket,
                server_hostname=hostname,
            )
            certificate_valid = True
        else:
            connection.sock = raw_socket

        connection.request("HEAD", path)

        response = connection.getresponse()

        return {
            "certificate_valid": certificate_valid,
            "status_code": response.status,
            "headers": {name.lower(): value for name, value in response.getheaders()},
        }

    except ssl.SSLCertVerificationError:
        return {
            "certificate_valid": False,
            "status_code": None,
            "headers": {},
        }
        
    except (OSError, ValueError, http.client.HTTPException) as error:
        print(f"Network error: {type(error).__name__}: {error}")

        return {
            "certificate_valid": certificate_valid,
            "status_code": None,
            "headers": {},
        }

    finally:
        if connection is not None:
            connection.close()

        if raw_socket is not None:
            raw_socket.close()
