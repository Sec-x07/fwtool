import subprocess
from rich.console import Console

console = Console()

DEFAULT_RULES = [
    # Allow loopback traffic
    ["iptables", "-C", "INPUT", "-i", "lo", "-j", "ACCEPT"],
    ["iptables", "-A", "INPUT", "-i", "lo", "-j", "ACCEPT"],

    # Allow established and related connections
    [
        "iptables", "-C", "INPUT",
        "-m", "conntrack",
        "--ctstate", "ESTABLISHED,RELATED",
        "-j", "ACCEPT"
    ],
    [
        "iptables", "-A", "INPUT",
        "-m", "conntrack",
        "--ctstate", "ESTABLISHED,RELATED",
        "-j", "ACCEPT"
    ],
]


def ensure_default_rules():
    """
    Ensure critical safety rules exist.
    Uses -C (check) before -A (append) to avoid duplicates.
    """
    for i in range(0, len(DEFAULT_RULES), 2):
        check_cmd = DEFAULT_RULES[i]
        add_cmd = DEFAULT_RULES[i + 1]

        result = subprocess.run(
            check_cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        if result.returncode != 0:
            console.print(
                f"[yellow]Applying safety rule:[/yellow] {' '.join(add_cmd)}"
            )
            subprocess.run(add_cmd, check=True)

