#!/bin/bash

# --- AUTOMATIC CONFIGURATION ---
# This line automatically gets the current directory where this script is saved
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_PATH="/usr/local/bin/searchby"

echo "1. Current directory detected as: $PROJECT_DIR"
cd "$PROJECT_DIR" || { echo "Error: Directory not found!"; exit 1; }

# --- FILE VERIFICATION CHECK ---
echo "Checking required files..."
if [ ! -f "searchby.py" ] || [ ! -f "requirements.txt" ]; then
    echo "Error: Missing required files in $PROJECT_DIR!"
    echo "Make sure both 'searchby.py' and 'requirements.txt' exist in this folder."
    exit 1
fi
echo "All required files found. Proceeding with installation..."

echo "2. Creating virtual environment (venv)..."
python3 -m venv venv

echo "3. Activating venv and installing requirements..."
source venv/bin/activate
pip install -r requirements.txt

echo "4. Creating the global executable wrapper in $BIN_PATH..."
sudo bash -c "cat << 'EOF' > $BIN_PATH
#!/bin/bash
$PROJECT_DIR/venv/bin/python3 $PROJECT_DIR/searchby.py \"\$@\"
EOF"

echo "5. Granting execution permissions to the wrapper..."
sudo chmod +x "$BIN_PATH"

echo "Done! You can now run your tool from anywhere using the 'searchby' command."