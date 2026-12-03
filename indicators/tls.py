def check_tls(network_result):
    if network_result is None:
        return None

    return network_result.get("certificate_valid")
