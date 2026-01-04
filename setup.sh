echo "Creating Virtual Environment" 
python3 -m venv .venv

echo "Activating Virtual Environment"
source .venv/bin/activate

echo "Installing dependencies"
pip install -r requirements.txt
