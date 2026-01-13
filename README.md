# ERP AI System

Sistem ERP terintegrasi dengan IoT dan AI untuk analisis data real-time.

## 🏗️ Arsitektur

```
IoT → MQTT (Mosquitto) → Node-RED → TimescaleDB
                                          ↓
ERP → MySQL ─────────────────────→ FastAPI Backend ←→ Gemini AI
                                          ↓
                                   Grafana Dashboard
```

## 📁 Struktur Project

- **backend/** - FastAPI backend service
- **node-red/** - Node-RED flows untuk IoT processing
- **grafana/** - Grafana dashboards & provisioning
- **database/** - Database migrations & init scripts
- **mqtt/** - MQTT/EMQX configurations
- **docker/** - Docker compose & configurations
- **docs/** - Dokumentasi lengkap

## 🚀 Quick Start

**Ready in 5 minutes!** [📖 See Full Quick Start Guide](QUICK_START.md)

```bash
# 1. Start Docker services
cd docker && docker-compose up -d

# 2. Setup users & database
cd ../scripts && python setup_users.py

# 3. Start backend
cd ../backend && pip install -r requirements.txt && python -m app.main

# 4. Import dashboards
cd ../scripts && python import_dashboards.py

# 5. Run demo
python demo_runner.py --scenario 1
```

**Default Login**: `admin` / `admin123`

## 📊 Services

| Service | Port | Description |
|---------|------|-------------|
| FastAPI | 8000 | Backend API |
| Mosquitto | 1883, 9001 | MQTT Broker |
| Node-RED | 1880 | IoT Flow Processing |
| MySQL | 3306 | ERP Database |
| TimescaleDB | 5433 | IoT Time-series DB |
| Grafana | 3000 | Dashboard |

## 📚 Dokumentasi

- [Setup Guide](docs/SETUP.md)
- [API Documentation](docs/API.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Phase 2 Roadmap](docs/PHASE2.md) ⭐ NEW

## 📝 Phase Development

### Phase 1 ✅
- Setup struktur folder
- Konfigurasi dasar services
- Docker compose setup

### Phase 2 ✅ COMPLETE
- ✅ Implementation backend FastAPI (20+ endpoints)
- ✅ Integrasi MQTT & Database (auto-store)
- ✅ Gemini AI service (full integration)
- ✅ Node-RED flows (MQTT to TimescaleDB)
- ✅ Sample data generators & demo scenarios
- ✅ Comprehensive testing (30+ tests)

[📖 Phase 2 Roadmap](docs/PHASE2.md) | [🎉 Phase 2 Complete Summary](PHASE2_COMPLETE.md)

### Phase 3 ✅ COMPLETE
- ✅ Authentication system (JWT + Role-based)
- ✅ User management (Login, Register, Protected endpoints)
- ✅ IoT Monitoring Dashboard (9 panels)
- ✅ ERP KPI Dashboard (11 panels)
- ✅ AI Insights Dashboard (6 panels)
- ✅ Default admin account (admin/admin123)

[🎉 Phase 3 Complete Summary](PHASE3_COMPLETE.md)

## 📄 License

MIT License
