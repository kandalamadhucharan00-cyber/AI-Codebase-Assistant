#!/usr/bin/env bash
# Render build script for backend

set -o errexit  # Exit on error

echo "=== Starting Render Build ==="

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo "=== Build Complete ==="
