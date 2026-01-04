from dataclasses import dataclass

VALID_ACTIONS = {
    "allow": "ACCEPT",
    "block": "DROP",
    "drop": "DROP",
    "reject": "REJECT",
}

VALID_DIRECTIONS = {
    "in": "INPUT",
    "out": "OUTPUT",
    "forward": "FORWARD",
}

VALID_PROTOCOLS = {"tcp", "udp", "icmp", "all"}


@dataclass
class FirewallRule:
    action: str
    chain: str
    protocol: str
    port: int | None = None
    source: str | None = None
    destination: str | None = None


class ParseError(Exception):
    pass


def parse_rule(tokens: list[str]) -> FirewallRule:
    if len(tokens) < 2:
        raise ParseError("Not enough arguments")

    # ---- ACTION ----
    action_word = tokens.pop(0)
    if action_word not in VALID_ACTIONS:
        raise ParseError(f"Invalid action: {action_word}")

    action = VALID_ACTIONS[action_word]

    # ---- DIRECTION ----
    direction_word = tokens.pop(0)
    if direction_word not in VALID_DIRECTIONS:
        raise ParseError(f"Invalid direction: {direction_word}")

    chain = VALID_DIRECTIONS[direction_word]

    # ---- PROTOCOL ----
    protocol = "all"
    port = None
    source = None
    destination = None

    if tokens and tokens[0] in VALID_PROTOCOLS:
        protocol = tokens.pop(0)

    # ---- PORT ----
    if protocol in {"tcp", "udp"}:
        if not tokens:
            raise ParseError("Port required for tcp/udp")

        try:
            port = int(tokens.pop(0))
        except ValueError:
            raise ParseError("Port must be a number")

        if not (1 <= port <= 65535):
            raise ParseError("Invalid port range")

    # ---- QUALIFIERS ----
    while tokens:
        keyword = tokens.pop(0)

        if keyword == "from":
            if not tokens:
                raise ParseError("Expected source after 'from'")
            source = tokens.pop(0)

        elif keyword == "to":
            if not tokens:
                raise ParseError("Expected destination after 'to'")
            destination = tokens.pop(0)

        else:
            raise ParseError(f"Unknown keyword: {keyword}")

    return FirewallRule(
        action=action,
        chain=chain,
        protocol=protocol,
        port=port,
        source=source,
        destination=destination,
    )

