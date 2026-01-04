#!/usr/bin/env bash

set -e

echo "======================================"
echo " fw installation script"
echo "======================================"
echo

# 1. Ensure pipx is installed
echo "[*] Ensuring pipx is installed..."
sudo apt update -y
sudo apt install -y pipx
pipx ensurepath

# 2. Install fw from local directory using pipx
echo "[*] Installing fw using pipx (local project)..."
pipx uninstall fw >/dev/null 2>&1 || true
pipx install .

# 3. Locate fw binary
FW_PATH="$HOME/.local/bin/fw"

if [ ! -x "$FW_PATH" ]; then
    echo "[✗] fw binary not found at $FW_PATH"
    exit 1
fi

# 4. Create a system-wide wrapper so sudo can see it
echo "[*] Creating system-wide launcher..."
sudo tee /usr/local/bin/fw >/dev/null <<EOF
#!/usr/bin/env bash
exec "$FW_PATH" "\$@"
EOF

sudo chmod +x /usr/local/bin/fw

echo
echo "[✔] Installation complete"
echo "[✔] fw is available for user and sudo"
echo
echo "Try:"
echo "  fw status"
echo "  sudo fw status"
