
#!/bin/bash
echo "--- Rani 3.0: Applying Knowledge & Speed Update ---"

pkill -f main.py

echo "Injecting new facts..."
python3 expand_instant_gk.py

find . -name "__pycache__" -type d -exec rm -rf {} +

echo "--- Update Applied! Starting Assistant... ---"
python3 main.py
