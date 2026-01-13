# Setup Guide - ERP AI System

## Prerequisites

### Required Software
- Docker Desktop 4.x atau lebih baru
- Docker Compose 2.x atau lebih baru
- Python 3.11 atau lebih baru
- Git

### Optional (untuk development)
- Node.js 18+ (untuk Node-RED development)
- PostgreSQL client (untuk database testing)
- MQTT client (untuk MQTT testing)

## Installation Steps

### 1. Clone Repository

```bash
git clone <repository-url>
cd erp_ai
```

### 2. Setup Environment Variables

#### Backend
```bash
cd backend
cp .env.example .env
# Edit .env dan sesuaikan konfigurasi
```

Key configurations yang perlu diubah:
- `GEMINI_API_KEY`: Dapatkan dari [Google AI Studio](https://makersuite.google.com/app/apikey)

#### Docker
```bash
cd docker
cp .env.example .env
# Edit .env jika perlu mengubah password database
```

### 3. Start Services dengan Docker

```bash
cd docker
docker-compose up -d
```

Services yang akan berjalan:
- Mosquitto (MQTT Broker): Port 1883, WebSocket 9001
- Node-RED: Port 1880
- TimescaleDB: Port 5433
- MySQL: Port 3306
- Grafana: Port 3000

Verify services:
```bash
docker-compose ps
```

### 4. Setup Python Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 5. Initialize Databases

Databases akan otomatis diinisialisasi saat pertama kali container dijalankan.

Verify:
```bash
# Connect ke TimescaleDB
docker exec -it erp_timescaledb psql -U postgres -d iot_data -c "\dt"

# Connect ke MySQL
docker exec -it erp_mysql mysql -u erp_user -ppassword -e "USE erp_data; SHOW TABLES;"
```

### 6. Run Backend API

```bash
cd backend
python -m app.main
```

API akan berjalan di: http://localhost:8000

Dokumentasi API: http://localhost:8000/api/docs

## Accessing Services

### Mosquitto MQTT
- MQTT: mqtt://localhost:1883
- WebSocket: ws://localhost:9001
- No authentication (development mode)

### Node-RED
- URL: http://localhost:1880

### Grafana
- URL: http://localhost:3000
- Username: admin
- Password: admin

### FastAPI
- URL: http://localhost:8000
- Docs: http://localhost:8000/api/docs

## Testing

### Test MQTT Connection

```bash
# Install MQTT client
pip install paho-mqtt

# Test publish
python -c "
import paho.mqtt.client as mqtt
client = mqtt.Client()
client.connect('localhost', 1883, 60)
client.publish('iot/sensors/temp1', '{\"value\": 25.5, \"unit\": \"C\"}')
"
```

### Test API

```bash
# Health check
curl http://localhost:8000/health

# Get sensors
curl http://localhost:8000/api/iot/sensors

# Get orders
curl http://localhost:8000/api/erp/orders
```

## Troubleshooting

### Docker containers not starting
```bash
# Check logs
docker-compose logs -f

# Restart specific service
docker-compose restart <service-name>
```

### Database connection errors
- Verify containers are running: `docker-compose ps`
- Check database logs: `docker-compose logs timescaledb` atau `docker-compose logs postgres`
- Verify credentials in `.env` files

### MQTT connection issues
- Verify MQTT port 1883 is not blocked
- Check Mosquitto logs: `docker-compose logs mosquitto`
- Test with mosquitto_pub/sub commands

## Next Steps

Setelah setup berhasil:
1. ✅ Verifikasi semua services berjalan
2. ✅ Test API endpoints
3. ✅ Check database connections
4. 🔄 Lanjut ke Phase 2: Implementation

## Support

Jika menemui masalah, check:
1. Docker logs: `docker-compose logs`
2. Backend logs: Check console output
3. Database connections: Test dengan psql atau pgAdmin
