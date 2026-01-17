#!/bin/bash
# Crypto Regime Intelligence Engine - Startup Script

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Crypto Regime Intelligence Engine${NC}"
echo -e "${GREEN}========================================${NC}"

# Check if Python is available
if ! command -v python &> /dev/null; then
    echo -e "${RED}Python is not installed. Please install Python 3.10+${NC}"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo -e "${YELLOW}Python version: ${PYTHON_VERSION}${NC}"

# Navigate to project directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Creating virtual environment...${NC}"
    python -m venv venv
fi

# Activate virtual environment
echo -e "${YELLOW}Activating virtual environment...${NC}"
if [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Install dependencies
echo -e "${YELLOW}Installing dependencies...${NC}"
pip install --upgrade pip -q
pip install -r requirements.txt -q

# Check for .env file
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}No .env file found. Copying from .env.example...${NC}"
    cp .env.example .env
    echo -e "${YELLOW}Please configure your .env file if needed.${NC}"
fi

# Run tests (optional)
if [ "$1" == "--test" ]; then
    echo -e "${YELLOW}Running tests...${NC}"
    python -m pytest app/tests/ -v --tb=short
    exit 0
fi

# Start the server
echo -e "${GREEN}Starting server...${NC}"
echo -e "${GREEN}API Documentation: http://localhost:8000/docs${NC}"
echo -e "${GREEN}Health Check: http://localhost:8000/health${NC}"
echo ""

python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
