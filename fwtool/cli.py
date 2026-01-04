#!/usr/bin/env python3

import os
import sys
from rich.console import Console

from fwtool.parser import parse_rule, ParseError
from fwtool.builder import build_iptables_command
from fwtool.executor import run_command, ExecutionError
from fwtool.state import load_state, remove_rule
from fwtool.safety import affects_ssh
from fwtool.defaults import ensure_default_rules

console = Console()


def ensure_root():
    if os.geteuid() != 0:
        console.print("[bold red][*] This tool must be run as root[/bold red]")
        console.print("Use: sudo fw ...")
        sys.exit(1)


def print_usage():
    console.print("[bold]Usage:[/bold]")
    console.print("  fw rule [--apply] <rule>")
    console.print("  fw list")
    console.print("  fw undo <id>")


def main():
    ensure_root()
    ensure_default_rules()

    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)

    command = sys.argv[1]

    # ================= RULE =================
    if command == "rule":
        tokens = sys.argv[2:]

        if not tokens:
            console.print("[bold red][*] No rule specified[/bold red]")
            print_usage()
            sys.exit(1)

        apply = False
        if "--apply" in tokens:
            apply = True
            tokens.remove("--apply")

        # ---- parse rule (NO dangling try) ----
        try:
            parsed = parse_rule(tokens)
        except ParseError as e:
            console.print(f"[bold red][✗] {e}[/bold red]")
            sys.exit(1)

        # ---- SSH safety check ----
        if apply and affects_ssh(parsed):
            console.print(
                "[bold red][*] WARNING:[/bold red] This rule may block SSH access."
            )
            console.print(
                "If you are connected remotely, you may lock yourself out."
            )
            confirm = input("Type 'YES' to continue: ")
            if confirm != "YES":
                console.print("[yellow]Aborted for safety[/yellow]")
                sys.exit(1)

        cmd = build_iptables_command(parsed)

        try:
            run_command(cmd, dry_run=not apply)
        except ExecutionError as e:
            console.print(f"[bold red][✗] iptables error:[/bold red] {e}")
            sys.exit(1)

    # ================= LIST =================
    elif command == "list":
        state = load_state()

        if not state["rules"]:
            console.print("[yellow]No rules applied yet[/yellow]")
            return

        console.print("[bold]Applied firewall rules:[/bold]")
        for rule in state["rules"]:
            console.print(
                f"[cyan]#{rule['id']}[/cyan] {' '.join(rule['command'])}"
            )

    # ================= UNDO =================
    elif command == "undo":
        if len(sys.argv) != 3:
            console.print("[bold red][✗] undo requires a rule id[/bold red]")
            sys.exit(1)

        try:
            rule_id = int(sys.argv[2])
        except ValueError:
            console.print("[bold red][✗] Rule id must be a number[/bold red]")
            sys.exit(1)

        try:
            rule = remove_rule(rule_id)
        except ValueError:
            console.print(f"[bold red][✗] Rule id {rule_id} not found[/bold red]")
            sys.exit(1)

        undo_cmd = rule["command"].copy()
        undo_cmd[1] = "-D"

        try:
            run_command(undo_cmd, dry_run=False)
        except ExecutionError as e:
            console.print(f"[bold red][✗] iptables error:[/bold red] {e}")
            sys.exit(1)

    # ================= UNKNOWN =================
    else:
        console.print(f"[bold red][✗] Unknown command '{command}'[/bold red]")
        print_usage()
        sys.exit(1)


if __name__ == "__main__":
    main()
