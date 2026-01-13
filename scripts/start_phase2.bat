@echo off
REM Phase 2 Quick Start Script for Windows

echo ========================================
echo 🚀 Starting Phase 2 - ERP AI System
echo ========================================
echo.

REM Check if running from project root
if not exist "README.md" (
    echo ❌ Error: Please run this script from the project root directory
    exit /b 1
)

REM Check Docker
echo 1️⃣ Checking Docker...
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker not found. Please install Docker Desktop first.
    exit /b 1
)
echo ✅ Docker found
echo.

REM Check Python
echo 2️⃣ Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.11+
    exit /b 1
)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% found
echo.

REM Check environment file
echo 3️⃣ Checking environment configuration...
if not exist "backend\.env" (
    echo ⚠️  backend\.env not found. Copying from example...
    copy backend\env.example backend\.env
    echo 📝 Please edit backend\.env and add your GEMINI_API_KEY
    echo    Press any key to continue after editing...
    pause >nul
)

findstr /C:"GEMINI_API_KEY=your_gemini_api_key_here" backend\.env >nul
if errorlevel 1 (
    echo ✅ GEMINI_API_KEY configured
) else (
    echo ⚠️  GEMINI_API_KEY not configured yet
    echo    Get your key from: https://makersuite.google.com/app/apikey
)
echo.

REM Start Docker services
echo 4️⃣ Starting Docker services...
cd docker
docker-compose up -d

echo.
echo ⏳ Waiting for services to be ready...
timeout /t 10 /nobreak >nul

REM Check services
echo.
echo 5️⃣ Checking service health...
docker-compose ps

REM Setup Python environment
echo.
echo 6️⃣ Setting up Python environment...
cd ..\backend

if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install -q -r requirements.txt

REM Run tests
echo.
echo 7️⃣ Running tests...
pytest tests\ -v --tb=short

REM Summary
echo.
echo ========================================
echo ✅ Phase 2 Setup Complete!
echo ========================================
echo.
echo Services are running:
echo   - Mosquitto MQTT: mqtt://localhost:1883
echo   - MySQL: localhost:3306
echo   - TimescaleDB: localhost:5433
echo   - Node-RED: http://localhost:1880
echo   - Grafana: http://localhost:3000 (admin/admin)
echo.
echo Next steps:
echo   1. cd backend
echo   2. venv\Scripts\activate
echo   3. python -m app.main
echo.
echo API will be available at: http://localhost:8000/api/docs
echo.
echo 📖 Read docs\PHASE2.md for detailed implementation guide
echo.
pause
