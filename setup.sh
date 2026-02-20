#!/bin/bash
# Setup script for Linux/Mac
# This creates a virtual environment and installs dependencies

echo "========================================"
echo "ML Project Setup"
echo "========================================"
echo ""

echo "[1/3] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    echo "Make sure Python 3 is installed"
    exit 1
fi

echo ""
echo "[2/3] Activating virtual environment..."
source venv/bin/activate

echo ""
echo "[3/3] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To use the project:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Generate sample data: python src/generate_sample_data.py"
echo "  3. Run training: python src/train.py --config configs/config.yaml"
echo ""
