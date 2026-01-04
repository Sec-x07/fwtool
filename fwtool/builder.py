from fwtool.parser import FirewallRule


def build_iptables_command(rule: FirewallRule) -> list[str]:
    """
    Converting a FirewallRule into an iptables command (as argv list).
    """

    cmd = ["iptables", "-A", rule.chain]

    # ---- Protocol ----
    if rule.protocol != "all":
        cmd.extend(["-p", rule.protocol])

    # ---- Port ----
    if rule.port is not None:
        cmd.extend(["--dport", str(rule.port)])

    # ---- Source / Destination ----
    if rule.source:
        cmd.extend(["-s", rule.source])

    if rule.destination:
        cmd.extend(["-d", rule.destination])

    # ---- Action ----
    cmd.extend(["-j", rule.action])

    return cmd

