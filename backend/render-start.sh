#!/usr/bin/env bash
# Render start script for backend

set -o errexit  # Exit on error

echo "=== Starting Application ==="

# Create necessary directories if they don't exist
mkdir -p app/uploads
mkdir -p app/vector_db

# Start the application
echo "Starting uvicorn server..."
uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-10000}
