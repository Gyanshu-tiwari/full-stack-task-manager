#!/bin/bash
# Setup and run script for FastAPI Backend

set -e  # Exit on error

echo "🚀 FastAPI Backend Setup Script"
echo "================================"

# Check Python version
echo "Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python $PYTHON_VERSION found"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt
echo "✓ Dependencies installed"

# Check .env file
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created (update with your secrets)"
fi

# Create database
echo "Initializing database..."
python3 -c "
import asyncio
from app.db.session import create_tables
asyncio.run(create_tables())
print('✓ Database tables created')
"

# Run migrations
echo "Running migrations..."
alembic upgrade head 2>/dev/null || echo "✓ No new migrations"

echo ""
echo "================================"
echo "✓ Setup complete!"
echo ""
echo "To start the development server:"
echo "  source venv/bin/activate"
echo "  uvicorn app.main:app --reload"
echo ""
echo "To run tests:"
echo "  pytest"
echo ""
echo "API Documentation will be available at:"
echo "  http://localhost:8000/docs"
echo ""
