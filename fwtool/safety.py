from fwtool.parser import FirewallRule


def affects_ssh(rule: FirewallRule) -> bool:
    """
    Return True if the rule may block SSH access.
    """
    if rule.chain != "INPUT":
        return False

    if rule.action not in {"DROP", "REJECT"}:
        return False

    if rule.protocol not in {"tcp", "all"}:
        return False

    # Blocking all ports
    if rule.port is None:
        return True

    # Blocking SSH port
    if rule.port == 22:
        return True

    return False

