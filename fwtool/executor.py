import subprocess
from rich.console import Console
from fwtool.state import add_rule
console = Console()


class ExecutionError(Exception):
    pass


def run_command(cmd: list[str], dry_run: bool = True) -> int | None:
    if dry_run:
        console.print("[bold yellow][*] DRY RUN[/bold yellow]")
        console.print(f"[cyan]{' '.join(cmd)}[/cyan]")
        return None

    console.print("[bold red][⚠] APPLYING FIREWALL RULE[/bold red]")
    console.print(f"[cyan]{' '.join(cmd)}[/cyan]")

    try:
        subprocess.run(
            cmd,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
    except subprocess.CalledProcessError as e:
        raise ExecutionError(e.stderr.strip())

    # Only record ADD rules
    if "-A" in cmd:
        rule_id = add_rule(cmd)
        console.print(f"[bold green][*] Rule added (id={rule_id})[/bold green]")
        return rule_id

    console.print("[bold green]✔ Rule removed[/bold green]")
    return None
