# 📚 DOKUMENTASI LENGKAP - ERP AI IoT Management System

> **Semua yang Anda butuhkan dalam 1 file!**

---

## 📖 Daftar Isi

1. [Ringkasan Project](#1-ringkasan-project)
2. [Quick Start - 5 Menit](#2-quick-start---5-menit)
3. [Setup Detail](#3-setup-detail)
4. [Konfigurasi Mosquitto](#4-konfigurasi-mosquitto)
5. [Arsitektur Sistem](#5-arsitektur-sistem)
6. [Struktur Project](#6-struktur-project)
7. [API Endpoints](#7-api-endpoints)
8. [Testing & Development](#8-testing--development)
9. [Deployment](#9-deployment)
10. [Troubleshooting](#10-troubleshooting)

---

## 1. Ringkasan Project

**ERP AI** adalah sistem manajemen IoT berbasis AI yang mengintegrasikan:
- 📡 **IoT Data Collection** via MQTT (Mosquitto)
- 🤖 **AI Analysis** dengan Google Gemini
- 📊 **Real-time Dashboard** dengan React.js
- 💾 **Data Storage** dengan SQLite

### Konfigurasi Anda
```
MQTT Broker: 10.109.10.15:1883 (Mosquitto)
Backend: Node.js + Express
Frontend: React.js
AI Engine: Google Gemini
Database: SQLite
```

### Technology Stack
- **Backend**: Node.js, Express, MQTT.js, Socket.IO
- **Frontend**: React 18, Axios, Recharts, Lucide Icons
- **AI**: Google Generative AI (Gemini)
- **Database**: SQLite3
- **Real-time**: Socket.IO

---

## 2. Quick Start - 5 Menit

### Langkah 1: Install Dependencies

```bash
# Backend
npm install

# Frontend
cd client
npm install
cd ..
```

### Langkah 2: Konfigurasi Environment

File `.env` sudah dibuat dengan konfigurasi Mosquitto Anda!

Anda hanya perlu menambahkan **Gemini API Key**:

1. Buka: https://makersuite.google.com/app/apikey
2. Login dengan Google Account
3. Klik "Create API Key"
4. Copy API key
5. Edit file `.env` dan ganti `your_gemini_api_key_here` dengan API key Anda

### Langkah 3: Jalankan Aplikasi

```bash
# Jalankan backend dan frontend bersamaan
npm run dev:all
```

**Atau jalankan terpisah:**

```bash
# Terminal 1 - Backend
npm run dev

# Terminal 2 - Frontend
cd client
npm start
```

### Langkah 4: Test dengan Data

```bash
# Terminal 3 - Kirim data test
npm run test:mqtt
```

### Langkah 5: Buka Dashboard

```
http://localhost:3000
```

**✅ Done!** Sistem Anda sudah berjalan!

---

## 3. Setup Detail

### Prerequisites

- ✅ Node.js v14+ (`node --version`)
- ✅ npm (`npm --version`)
- ✅ Mosquitto broker running di 10.109.10.15:1883
- ✅ Gemini API Key

### Install Step by Step

#### 1. Clone/Download Project

Anda sudah berada di `D:\Apps\erp_ai`

#### 2. Install Dependencies Backend

```bash
npm install
```

Packages yang terinstall:
- express - Web framework
- mqtt - MQTT client
- @google/generative-ai - Gemini AI
- sqlite3 - Database
- socket.io - Real-time communication
- cors, dotenv, body-parser

#### 3. Install Dependencies Frontend

```bash
cd client
npm install
cd ..
```

Packages yang terinstall:
- react, react-dom - UI framework
- axios - HTTP client
- socket.io-client - Real-time client
- recharts - Charts library
- lucide-react - Icons

#### 4. Verifikasi Installation

```bash
npm run check
```

Script ini akan check:
- Node.js version
- npm installation
- Backend dependencies
- Frontend dependencies
- .env configuration
- Gemini API key

---

## 4. Konfigurasi Mosquitto

### Koneksi ke Broker

Sistem sudah dikonfigurasi untuk Mosquitto Anda:

```
Host: 10.109.10.15
Port: 1883
Protocol: mqtt://
Topic Pattern: erp/iot/#
```

### Test Koneksi

#### Menggunakan mosquitto-clients

```bash
# Subscribe (Terminal 1)
mosquitto_sub -h 10.109.10.15 -p 1883 -t "erp/iot/#" -v

# Publish (Terminal 2)
mosquitto_pub -h 10.109.10.15 -p 1883 -t "erp/iot/sensor1" \
  -m '{"temperature":25.5,"humidity":60,"pressure":1013}'
```

#### Menggunakan Script Test

```bash
npm run test:mqtt
```

Script akan otomatis:
- Connect ke 10.109.10.15:1883
- Kirim data sensor setiap 5 detik
- Menampilkan data yang dikirim

### Jika Mosquitto Pakai Authentication

Edit `services/mqttService.js`, cari:

```javascript
this.client = mqtt.connect(brokerUrl, {
  clientId: `erp_ai_${Math.random().toString(16).substr(2, 8)}`,
  clean: true,
  connectTimeout: 4000,
  reconnectPeriod: 1000,
});
```

Tambahkan:

```javascript
this.client = mqtt.connect(brokerUrl, {
  clientId: `erp_ai_${Math.random().toString(16).substr(2, 8)}`,
  clean: true,
  connectTimeout: 4000,
  reconnectPeriod: 1000,
  username: process.env.MQTT_USERNAME,  // Tambahkan
  password: process.env.MQTT_PASSWORD   // Tambahkan
});
```

Tambahkan di `.env`:

```env
MQTT_USERNAME=your_username
MQTT_PASSWORD=your_password
```

### Struktur Topic yang Disarankan

```
erp/iot/
├── production/
│   ├── line1/sensor1      → Sensor suhu line 1
│   ├── line1/sensor2      → Sensor humidity line 1
│   ├── line2/sensor1      → Sensor tekanan line 2
│   └── line2/sensor2      → Sensor kecepatan line 2
├── warehouse/
│   ├── zone-a/temperature → Suhu gudang zona A
│   ├── zone-a/humidity    → Kelembaban zona A
│   ├── zone-b/temperature → Suhu gudang zona B
│   └── zone-b/humidity    → Kelembaban zona B
├── quality/
│   ├── inspector1         → Quality check inspector 1
│   └── inspector2         → Quality check inspector 2
└── energy/
    ├── meter1             → Energy meter 1
    └── meter2             → Energy meter 2
```

Dashboard subscribe ke `erp/iot/#` dan menerima semua data.

### Contoh Data JSON

```json
{
  "temperature": 25.5,
  "humidity": 60,
  "pressure": 1013,
  "light": 500,
  "device_id": "SENSOR_001",
  "location": "Production Line 1",
  "battery": 85,
  "status": "active",
  "timestamp": "2026-01-07T10:30:00Z"
}
```

---

## 5. Arsitektur Sistem

### Data Flow

```
IoT Device/Sensor
    ↓ (MQTT Publish)
Mosquitto Broker (10.109.10.15:1883)
    ↓ (Subscribe)
Backend (Node.js)
    ├→ MQTT Service (receive message)
    ├→ AI Service (analyze with Gemini)
    ├→ Database (save data + analysis)
    └→ Socket.IO (broadcast to clients)
        ↓
React Dashboard (Real-time update)
```

### Component Interaction

```
┌─────────────────────────────────────────┐
│         IoT Devices/Sensors             │
└──────────────┬──────────────────────────┘
               │ MQTT Protocol
┌──────────────▼──────────────────────────┐
│    Mosquitto Broker (10.109.10.15)     │
└──────────────┬──────────────────────────┘
               │ Subscribe
┌──────────────▼──────────────────────────┐
│         Backend Server (Node.js)        │
│  ┌───────────────────────────────────┐  │
│  │   MQTT Service (mqttService.js)   │  │
│  └──────────┬────────────────────────┘  │
│             ▼                            │
│  ┌──────────────────────────────────┐   │
│  │    AI Service (aiService.js)     │   │
│  │    • Gemini AI Analysis          │   │
│  │    • Generate Insights           │   │
│  │    • Detect Anomalies            │   │
│  └──────────┬───────────────────────┘   │
│             ▼                            │
│  ┌──────────────────────────────────┐   │
│  │  Database Service (dbService.js) │   │
│  │    • SQLite Storage              │   │
│  │    • Historical Data             │   │
│  └──────────┬───────────────────────┘   │
│             ▼                            │
│  ┌──────────────────────────────────┐   │
│  │   REST API + Socket.IO           │   │
│  └──────────┬───────────────────────┘   │
└─────────────┼───────────────────────────┘
              │ HTTP + WebSocket
┌─────────────▼───────────────────────────┐
│      React.js Dashboard (Frontend)      │
│  • Real-time Updates                    │
│  • Data Visualization                   │
│  • Statistics Cards                     │
│  • Interactive Charts                   │
└─────────────────────────────────────────┘
```

### Database Schema

**Table: iot_data**
```sql
CREATE TABLE iot_data (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  topic TEXT NOT NULL,
  data TEXT NOT NULL,
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

**Table: ai_analysis**
```sql
CREATE TABLE ai_analysis (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  data_id INTEGER,
  summary TEXT,
  insights TEXT,
  anomalies TEXT,
  recommendations TEXT,
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (data_id) REFERENCES iot_data(id)
);
```

---

## 6. Struktur Project

```
erp_ai/
│
├── server.js                      # Main server file
├── package.json                   # Backend dependencies
├── .env                          # Configuration (SUDAH DIBUAT!)
├── .gitignore                    # Git ignore rules
│
├── services/                      # Backend services
│   ├── mqttService.js            # MQTT operations
│   ├── aiService.js              # AI analysis with Gemini
│   └── dbService.js              # Database operations
│
├── data/                         # Database storage
│   └── erp.db                    # SQLite database (auto-created)
│
├── client/                       # React.js frontend
│   ├── package.json
│   ├── public/
│   │   └── index.html
│   └── src/
│       ├── index.js
│       ├── App.js                # Main app component
│       └── components/
│           ├── Dashboard.js      # Main dashboard
│           ├── StatCard.js       # Statistics cards
│           ├── DataTable.js      # Data table
│           └── DataChart.js      # Charts
│
├── examples/                     # Code examples
│   ├── mqtt-publisher-example.js # Publisher example
│   ├── api-client-example.js     # API client example
│   └── README.md
│
├── scripts/                      # Utility scripts
│   ├── setup.js                  # Setup wizard
│   └── check-dependencies.js     # Dependency checker
│
├── test-mqtt.js                  # Quick MQTT test
└── DOKUMENTASI_LENGKAP.md       # This file!
```

### Key Files

| File | Description |
|------|-------------|
| `server.js` | Express server, Socket.IO, API routes |
| `services/mqttService.js` | Connect to Mosquitto, handle messages |
| `services/aiService.js` | Gemini AI integration and analysis |
| `services/dbService.js` | SQLite CRUD operations |
| `client/src/App.js` | React app, Socket.IO client |
| `client/src/components/Dashboard.js` | Main dashboard UI |

---

## 7. API Endpoints

Base URL: `http://localhost:5000/api`

### GET /api/health

Health check endpoint.

**Response:**
```json
{
  "status": "OK",
  "mqtt": true,
  "timestamp": "2026-01-07T10:30:00.000Z"
}
```

### GET /api/iot-data

Get recent IoT data with AI analysis.

**Query Parameters:**
- `limit` (optional): Number of records, default 50

**Example:**
```bash
curl http://localhost:5000/api/iot-data?limit=10
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "topic": "erp/iot/sensor1",
      "data": {
        "temperature": 25.5,
        "humidity": 60
      },
      "summary": "Temperature is within normal range",
      "insights": ["Stable readings", "No issues detected"],
      "anomalies": [],
      "recommendations": ["Continue monitoring"],
      "timestamp": "2026-01-07T10:30:00.000Z"
    }
  ]
}
```

### GET /api/iot-data/:id

Get specific IoT data by ID.

**Example:**
```bash
curl http://localhost:5000/api/iot-data/1
```

### POST /api/analyze

Manually trigger AI analysis on custom data.

**Body:**
```json
{
  "topic": "erp/iot/sensor1",
  "data": {
    "temperature": 35,
    "humidity": 80
  }
}
```

**Response:**
```json
{
  "success": true,
  "analysis": {
    "summary": "High temperature detected",
    "insights": ["Temperature 35°C above normal"],
    "anomalies": ["High temperature alert"],
    "recommendations": ["Check cooling system", "Immediate action required"]
  }
}
```

### GET /api/statistics

Get system statistics.

**Response:**
```json
{
  "success": true,
  "stats": {
    "total_messages": 1234,
    "unique_topics": 15,
    "analyzed_messages": 1200,
    "first_message": "2026-01-01T00:00:00.000Z",
    "last_message": "2026-01-07T10:30:00.000Z"
  }
}
```

---

## 8. Testing & Development

### Available Scripts

```bash
# Development
npm run dev              # Backend with auto-reload
npm run dev:all          # Backend + Frontend together
npm run client           # Frontend only

# Testing
npm run test:mqtt        # Test MQTT connection
npm run example:publisher # Run publisher example
npm run example:api      # Run API client example

# Utilities
npm run setup            # Install all dependencies
npm run check            # Check dependencies and config
npm run setup:wizard     # Interactive setup wizard

# Production
npm start                # Production mode
npm run build            # Build frontend for production
```

### Testing MQTT Connection

**Method 1: Using test script**
```bash
npm run test:mqtt
```

Output:
```
🚀 Starting MQTT Test Script...
📡 Broker: mqtt://10.109.10.15
📬 Topic: erp/iot/sensor1
✅ Connected to MQTT broker
📤 [10:30:45] Data published:
   🌡️  Temperature: 25.5°C
   💧 Humidity: 60%
   📊 Pressure: 1013 hPa
```

**Method 2: Using publisher example**
```bash
npm run example:publisher
```

**Method 3: Using mosquitto_pub**
```bash
mosquitto_pub -h 10.109.10.15 -p 1883 -t "erp/iot/sensor1" \
  -m '{"temperature":25.5,"humidity":60}'
```

### Testing API

**Method 1: Using API client example**
```bash
npm run example:api
```

**Method 2: Using curl**
```bash
# Health check
curl http://localhost:5000/api/health

# Get data
curl http://localhost:5000/api/iot-data?limit=5

# Statistics
curl http://localhost:5000/api/statistics

# Analyze data
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"topic":"erp/iot/test","data":{"temperature":30}}'
```

### Development Tips

1. **Hot Reload**: Backend menggunakan nodemon, frontend menggunakan React hot reload
2. **Logs**: Lihat terminal untuk backend logs dan browser console untuk frontend
3. **Database**: File database di `data/erp.db`, bisa dibuka dengan SQLite browser
4. **Port Changes**: Edit `.env` untuk mengubah port

---

## 9. Deployment

### Option 1: Traditional VPS

#### Server Setup
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# Install PM2
sudo npm install -g pm2

# Install Nginx
sudo apt install -y nginx
```

#### Deploy Application
```bash
# Clone/upload project
cd /var/www
git clone your-repo.git erp_ai
cd erp_ai

# Install dependencies
npm run setup

# Build frontend
cd client && npm run build && cd ..

# Configure .env for production
nano .env
# Set production values

# Start with PM2
pm2 start server.js --name erp-ai
pm2 save
pm2 startup
```

#### Nginx Configuration
```nginx
# /etc/nginx/sites-available/erp-ai
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        root /var/www/erp_ai/client/build;
        try_files $uri /index.html;
    }

    location /api {
        proxy_pass http://localhost:5000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    location /socket.io {
        proxy_pass http://localhost:5000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/erp-ai /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Option 2: Docker

Create `Dockerfile`:
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install --production
COPY . .
WORKDIR /app/client
RUN npm install && npm run build
WORKDIR /app
EXPOSE 5000
CMD ["node", "server.js"]
```

Run:
```bash
docker build -t erp-ai .
docker run -d -p 5000:5000 --env-file .env erp-ai
```

---

## 10. Troubleshooting

### MQTT Connection Issues

**Error: ECONNREFUSED**

Penyebab:
- Mosquitto tidak running
- IP/port salah
- Firewall block

Solusi:
```bash
# Check Mosquitto running
sudo systemctl status mosquitto  # Linux
Get-Service mosquitto           # Windows PowerShell

# Test connection
ping 10.109.10.15
telnet 10.109.10.15 1883

# Check firewall
sudo ufw status                 # Linux
netstat -an | findstr 1883      # Windows
```

**Error: Connection timeout**

Solusi:
1. Pastikan Mosquitto accessible dari network Anda
2. Check firewall settings
3. Verify broker URL di `.env`

### Gemini AI Issues

**Error: API key not configured**

Solusi:
1. Cek `.env` file ada dan berisi API key
2. Restart aplikasi setelah update `.env`
3. Verify API key valid di Google AI Studio

**Error: Quota exceeded**

Solusi:
1. Check quota di Google AI Studio
2. Upgrade plan jika perlu
3. Implement rate limiting

### Dashboard Issues

**Dashboard tidak update**

Solusi:
1. Check browser console untuk errors
2. Verify backend running
3. Check Socket.IO connection status
4. Refresh page (Ctrl+R)

**Data tidak muncul**

Solusi:
1. Kirim test data: `npm run test:mqtt`
2. Check backend logs
3. Verify MQTT topic match
4. Check database: `sqlite3 data/erp.db "SELECT * FROM iot_data LIMIT 5;"`

### Performance Issues

**High CPU usage**

Solusi:
```bash
# Check processes
top                    # Linux
Task Manager          # Windows

# Restart app
pm2 restart erp-ai
```

**Memory issues**

Solusi:
```bash
# Check memory
free -m               # Linux

# Limit Node.js memory
pm2 start server.js --name erp-ai --max-memory-restart 500M
```

**Database slow**

Solusi:
```bash
# Vacuum database
sqlite3 data/erp.db "VACUUM;"

# Check size
du -sh data/erp.db
```

### Port Already in Use

```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

### Module Not Found

```bash
# Clean install
rm -rf node_modules package-lock.json
npm install

# Frontend
cd client
rm -rf node_modules package-lock.json
npm install
```

---

## 📞 Support & Resources

### Quick Commands

```bash
# Check status
npm run check

# View logs
npm run dev          # Backend logs
cd client && npm start  # Frontend logs

# Test MQTT
npm run test:mqtt

# Restart application
pm2 restart erp-ai   # Production
# Ctrl+C and rerun   # Development
```

### Useful Links

- **Gemini API**: https://makersuite.google.com/app/apikey
- **MQTT Documentation**: https://mqtt.org/
- **Mosquitto**: https://mosquitto.org/
- **React**: https://react.dev/
- **Socket.IO**: https://socket.io/

### Contact

- Create GitHub issue
- Check documentation
- Review examples folder

---

## ✅ Checklist

Setup Checklist:
- [ ] Node.js installed
- [ ] Dependencies installed (backend & frontend)
- [ ] `.env` file created and configured
- [ ] Gemini API key obtained and set
- [ ] Mosquitto broker accessible (10.109.10.15:1883)
- [ ] Backend running without errors
- [ ] Frontend accessible at http://localhost:3000
- [ ] MQTT connection successful
- [ ] Test data sent and received
- [ ] Dashboard showing real-time data
- [ ] AI analysis working

---

**🎉 Selamat! Sistem ERP AI Anda siap digunakan!**

Untuk bantuan lebih lanjut, lihat bagian [Troubleshooting](#10-troubleshooting).

---

**Version**: 1.0.0  
**Last Updated**: January 2026  
**License**: ISC

