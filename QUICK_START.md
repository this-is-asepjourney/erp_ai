# 🚀 Quick Start Guide - ERP AI System

Panduan cepat untuk menjalankan sistem ERP AI dari awal hingga siap digunakan.

## 📋 Prerequisites

- ✅ Docker & Docker Compose
- ✅ Python 3.11+
- ✅ Git

## ⚡ Quick Start (5 Menit)

### 1. Clone & Setup (1 menit)
```bash
# Clone repository
git clone <repo-url>
cd erp_ai

# Copy environment files
cp backend/env.example backend/.env
cp docker/env.example docker/.env

# Edit backend/.env dan tambahkan GEMINI_API_KEY
# Dapatkan dari: https://makersuite.google.com/app/apikey
```

### 2. Start Services (2 menit)
```bash
# Start Docker services
cd docker
docker-compose up -d

# Wait for services to be ready
sleep 20

# Verify services
docker-compose ps
```

### 3. Setup Backend (1 menit)
```bash
cd ../backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### 4. Initialize Database & Users (30 detik)
```bash
cd ../scripts

# Setup users table & create admin account
python setup_users.py
```

### 5. Start Backend & Import Dashboards (30 detik)
```bash
# Terminal 1: Start backend
cd ../backend
python -m app.main

# Terminal 2: Import Grafana dashboards
cd ../scripts
python import_dashboards.py
```

## ✅ Verify Setup

### Check All Services:
```bash
python scripts/check_services.py
```

Expected: All services ✅ running

### Test Authentication:
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{"username": "admin", "password": "admin123"}'
```

Expected: JWT token returned

### Access Web Interfaces:
- **API Docs**: http://localhost:8000/api/docs
- **Grafana**: http://localhost:3000 (admin/admin)
- **Node-RED**: http://localhost:1880

## 🎮 Run Demo

### Generate Sample Data:
```bash
# Terminal 3: Run demo
cd scripts
python demo_runner.py --scenario 1
```

This will:
1. Generate 15 ERP orders
2. Generate IoT sensor data for 30 seconds
3. Auto-store to databases

### View Results:
1. **Grafana Dashboards**: http://localhost:3000/dashboards
   - IoT Monitoring
   - ERP KPI
   - AI Insights

2. **API Queries**:
```bash
# Get sensors
curl http://localhost:8000/api/iot/sensors

# Get orders
curl http://localhost:8000/api/erp/orders

# Get KPI
curl http://localhost:8000/api/erp/kpi
```

## 🔐 Login & Authentication

### 1. Login via API:
```bash
# Get token
TOKEN=$(curl -s -X POST http://localhost:8000/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{"username": "admin", "password": "admin123"}' \
  | jq -r '.access_token')

echo $TOKEN
```

### 2. Use Token:
```bash
# Get current user
curl http://localhost:8000/api/auth/me \
  -H "Authorization: Bearer $TOKEN"

# Protected endpoint example
curl http://localhost:8000/api/iot/sensors \
  -H "Authorization: Bearer $TOKEN"
```

### 3. Register New User:
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H 'Content-Type: application/json' \
  -d '{
    "username": "user1",
    "email": "user1@example.com",
    "password": "password123",
    "full_name": "User One"
  }'
```

## 🤖 Use AI Features

### 1. Chat with AI:
```bash
curl -X POST http://localhost:8000/api/ai/chat \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"message": "Bagaimana status operasional hari ini?"}'
```

### 2. Analyze Data:
```bash
curl -X POST http://localhost:8000/api/ai/analyze \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "data_type": "combined",
    "time_range": "24h"
  }'
```

### 3. Get Summary:
```bash
curl http://localhost:8000/api/ai/summary?time_range=24h \
  -H "Authorization: Bearer $TOKEN"
```

## 📊 Dashboard Overview

### IoT Monitoring Dashboard
- Real-time sensor readings
- Temperature, Humidity, Pressure
- 24-hour trends
- Status distribution

### ERP KPI Dashboard
- Total orders & revenue
- Inventory value
- Production efficiency
- Sales trends
- Low stock alerts

### AI Insights Dashboard
- IoT & Production correlation
- AI endpoint documentation
- Usage examples
- Data coverage

## 🧪 Run Tests

```bash
cd backend
pytest tests/ -v
```

Expected: 30+ tests passing

## 🛑 Stop Services

```bash
# Stop Docker services
cd docker
docker-compose down

# Stop backend (Ctrl+C)
```

## 📝 Default Accounts

### Backend API:
- **Username**: admin
- **Password**: admin123
- **Role**: admin

### Grafana:
- **Username**: admin
- **Password**: admin

## 🔧 Troubleshooting

### Services Not Starting:
```bash
# Check Docker logs
cd docker
docker-compose logs -f

# Restart specific service
docker-compose restart <service-name>
```

### Backend Won't Start:
```bash
# Check if all Docker services are running
python scripts/check_services.py

# Verify Python dependencies
cd backend
pip install -r requirements.txt
```

### Login Fails:
```bash
# Re-setup users table
python scripts/setup_users.py
```

### Dashboards Not Showing:
```bash
# Re-import dashboards
python scripts/import_dashboards.py
```

## 📚 Next Steps

1. ✅ **Setup Complete**: System is running
2. ✅ **Data Generated**: Sample data available
3. ✅ **Dashboards Ready**: 3 dashboards imported
4. 🎯 **Start Exploring**: Use API docs to explore endpoints
5. 🤖 **Try AI Features**: Ask AI about your data
6. 📊 **Monitor**: Watch real-time data in Grafana

## 📞 Help & Documentation

- **Full Documentation**: [PHASE3_COMPLETE.md](PHASE3_COMPLETE.md)
- **API Documentation**: [docs/API.md](docs/API.md)
- **Architecture**: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **Phase 2 Details**: [PHASE2_COMPLETE.md](PHASE2_COMPLETE.md)

## ✨ Features Available

- ✅ **20+ API Endpoints** (IoT, ERP, AI, Auth)
- ✅ **MQTT Integration** (Auto-store sensor data)
- ✅ **AI Analysis** (Gemini-powered insights)
- ✅ **3 Grafana Dashboards** (30+ panels)
- ✅ **Authentication** (JWT + Role-based)
- ✅ **Sample Data Generators**
- ✅ **30+ Tests**

## 🎉 You're Ready!

System is now fully operational and ready for:
- 📊 Real-time monitoring
- 🤖 AI-powered insights
- 📈 Business analytics
- 🔐 Secure access
- 📱 Dashboard visualization

**Enjoy your ERP AI System!** 🚀
