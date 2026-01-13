#!/bin/bash
# Phase 2 Quick Start Script

echo "🚀 Starting Phase 2 - ERP AI System"
echo "===================================="
echo ""

# Check if running from project root
if [ ! -f "README.md" ]; then
    echo "❌ Error: Please run this script from the project root directory"
    exit 1
fi

# Check Docker
echo "1️⃣ Checking Docker..."
if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install Docker first."
    exit 1
fi
echo "✅ Docker found"

# Check Python
echo ""
echo "2️⃣ Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.11+"
    exit 1
fi
PYTHON_VERSION=$(python3 --version | cut -d" " -f2 | cut -d"." -f1-2)
echo "✅ Python $PYTHON_VERSION found"

# Check environment file
echo ""
echo "3️⃣ Checking environment configuration..."
if [ ! -f "backend/.env" ]; then
    echo "⚠️  backend/.env not found. Copying from example..."
    cp backend/env.example backend/.env
    echo "📝 Please edit backend/.env and add your GEMINI_API_KEY"
    echo "   Press Enter to continue after editing..."
    read -r
fi

if ! grep -q "GEMINI_API_KEY=your_gemini_api_key_here" backend/.env; then
    echo "✅ GEMINI_API_KEY configured"
else
    echo "⚠️  GEMINI_API_KEY not configured yet"
    echo "   Get your key from: https://makersuite.google.com/app/apikey"
fi

# Start Docker services
echo ""
echo "4️⃣ Starting Docker services..."
cd docker
docker-compose up -d

echo ""
echo "⏳ Waiting for services to be ready..."
sleep 10

# Check services
echo ""
echo "5️⃣ Checking service health..."
docker-compose ps

# Setup Python environment
echo ""
echo "6️⃣ Setting up Python environment..."
cd ../backend

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install -q -r requirements.txt

# Run tests
echo ""
echo "7️⃣ Running tests..."
pytest tests/ -v --tb=short

# Summary
echo ""
echo "✅ Phase 2 Setup Complete!"
echo "=========================="
echo ""
echo "Services are running:"
echo "  - Mosquitto MQTT: mqtt://localhost:1883"
echo "  - MySQL: localhost:3306"
echo "  - TimescaleDB: localhost:5433"
echo "  - Node-RED: http://localhost:1880"
echo "  - Grafana: http://localhost:3000 (admin/admin)"
echo ""
echo "Next steps:"
echo "  1. cd backend"
echo "  2. source venv/bin/activate"
echo "  3. python -m app.main"
echo ""
echo "API will be available at: http://localhost:8000/api/docs"
echo ""
echo "📖 Read docs/PHASE2.md for detailed implementation guide"
