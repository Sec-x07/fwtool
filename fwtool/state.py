import os
import yaml
from datetime import datetime

STATE_DIR = "/var/lib/fwtool"
STATE_FILE = os.path.join(STATE_DIR, "state.yaml")


def _ensure_state_file():
    os.makedirs(STATE_DIR, exist_ok=True)
    if not os.path.exists(STATE_FILE):
        with open(STATE_FILE, "w") as f:
            yaml.safe_dump({"rules": [], "last_id": 0}, f)


def load_state():
    _ensure_state_file()
    with open(STATE_FILE, "r") as f:
        return yaml.safe_load(f)


def save_state(state):
    with open(STATE_FILE, "w") as f:
        yaml.safe_dump(state, f)


def add_rule(cmd: list[str]):
    state = load_state()

    last_id = state.get("last_id", 0)
    rule_id = last_id + 1

    state["last_id"] = rule_id
    state["rules"].append({
        "id": rule_id,
        "command": cmd,
        "added_at": datetime.utcnow().isoformat()
    })

    save_state(state)
    return rule_id


def remove_rule(rule_id: int):
    state = load_state()
    rules = state["rules"]

    for rule in rules:
        if rule["id"] == rule_id:
            rules.remove(rule)
            save_state(state)
            return rule

    raise ValueError("Rule ID not found")

