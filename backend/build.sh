#!/bin/bash
# This script prepares the application for deployment

# Create necessary directories
mkdir -p frontend/public

# Copy frontend files
cp -r ../frontend/public/* frontend/public/

# Install dependencies
pip install -r requirements.txt

echo "Build completed successfully!" 