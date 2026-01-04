
# Fw
Human-Friendly Firewall Manager for Linux (iptables)

`fw` is a command-line tool that simplifies Linux firewall management by translating **human-readable intent** into **safe, deterministic iptables rules**. 
Setup process works best with **bash** shell.

Instead of memorizing complex `iptables` syntax, users describe *what they want*, and `fw` handles **validation, safety checks, execution, state tracking, and undo**.

This project is designed for **learning, experimentation, and practical system security**, with safety as a first-class concern.

## Why this project exsist

`iptables` is powerful but unforgiving:
- Commands are hard to remember
- Small mistakes can lock you out of your system
- Undoing changes is tedious and error-prone

`fw` solves this by:
- Providing a **controlled, readable grammar**
- Enforcing **safe defaults**
- Preventing **SSH lockouts**
- Tracking and undoing only what *it* applies

This is **not a replacement** for iptables — it is a **safe interface on top of it**.


## Key Features
- Human-readable firewall rules
- Deterministic iptables command generation
- Dry-run by default
- Explicit apply (`--apply`)
- SSH lockout protection
- Default safety rules (loopback, ESTABLISHED)
- Persistent state tracking
- Exact undo support
- Kali Linux–friendly installation
- No shell injection (no `shell=True`)
- Minimal dependencies
## Installation

Installation Process

```bash
https://github.com/Sec-x07/fwtool.git
```
After installation do this
```bash
cd fwtool
chmod +x install.sh setup.py setup.sh
```
Setup
``` bash 
sudo ./install.sh
sudo python3 setup.py 
sudo setup.sh 
```


## Usage/Examples
```bash 
sudo fw 
```
Usage:
- fw rule [--apply] <rule>      
- fw list   
- fw undo <id>

All commands follow this structure:

```bash 
fw <command> [options]
```
### Command	Purpose
| Command            | Purpose                                                                |
| ----------------- | ------------------------------------------------------------------ |
| rule | create a firewall rule |
| list | shows rules applied by fw |
| undo | remove a previously applied rule |

### Creating firewall rule
```bash 
fw rule [--apply] <action> <direction> <protocol> <port>
````


### Dry-run Mode 
Dry-run mode shows exactly what iptables command would run, without changing the system.
```bash 
sudo fw rule block in tcp 1234
```
### Apply Rule 
```bash 
sudo fw rule --apply allow out udp 53
```

## Explanation

#### 1. Action 
| Action             | Meaning                                                                |
| ----------------- | ------------------------------------------------------------------ |
| allow | accept traffic |
| block | drop traffic |
| drop | drop traffic(alias of block) |

#### 2. Direction 
| Direction             | iptables chain                                                                |
| ----------------- | ------------------------------------------------------------------ |
| in | INPUT |
| out | OUTPUT |
| forward | FORWARD |

#### 3. Protocol 
- tcp
- udp
- icmp 
- all 
Example: 
```bash 
sudo fw rule allow out udp 53
```
### SSH safety protection 
Rules that could lock you out of the system are automatically detected.
```bash 
sudo fw rule --apply block in tcp 22
sudo fw rule --apply block in all
```

### Listing applied rules
To see all rules that were applied using fw: 
```bash 
sudo fw list
```
### Undoing rules 
Every applied rule gets a unique ID. 
```bash 
sudo fw undo 1
```
What happens:
- The exact inverse iptables command is executed
- The rule is removed from state
- Undo operations are not stored again

## Recommended workflow
1. Always start with dry-run: 
    ```bash 
    sudo fw rule block in tcp 1234
    ```
2. Verify output
3. Apply only when confident:
```bash 
sudo fw rule --apply block in tcp 1234
```
4. List rules: 
```bash 
sudo fw list
```
5. Undo when needed: 
```bash 
sudo fw undo <id>
```
