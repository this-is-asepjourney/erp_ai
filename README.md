# 🚀 ERP AI - IoT Management System

> Sistem ERP berbasis AI untuk mengelola data IoT via MQTT dengan Gemini AI

## ⚡ Quick Start

### 1. Install Dependencies
```bash
npm run setup
```

### 2. Konfigurasi
File `.env` sudah dibuat! Anda hanya perlu:

1. Dapatkan Gemini API Key: https://makersuite.google.com/app/apikey
2. Edit `.env` dan ganti `your_gemini_api_key_here` dengan API key Anda

### 3. Jalankan
```bash
npm run dev:all
```

### 4. Test & Buka
```bash
# Terminal baru - kirim data test
npm run test:mqtt

# Buka dashboard
http://localhost:3000
```

## 📚 Dokumentasi Lengkap

**Semua dokumentasi ada dalam 1 file:**

➡️ **[DOKUMENTASI_LENGKAP.md](DOKUMENTASI_LENGKAP.md)** ⬅️

Isi dokumentasi:
- 🚀 Quick Start (5 menit)
- ⚙️ Setup Detail
- 📡 Konfigurasi Mosquitto (10.109.10.15:1883)
- 🏗️ Arsitektur Sistem
- 📁 Struktur Project
- 🔌 API Endpoints
- 🧪 Testing & Development
- 🚢 Deployment
- 🔧 Troubleshooting

## 🎯 Konfigurasi Anda

```
MQTT Broker: 10.109.10.15:1883 (Mosquitto)
Backend: http://localhost:5000
Frontend: http://localhost:3000
Database: SQLite (./data/erp.db)
AI Engine: Google Gemini
```

## 📦 Scripts

```bash
npm run dev:all          # Backend + Frontend
npm run dev              # Backend only
npm run test:mqtt        # Test MQTT connection
npm run check            # Check dependencies
npm run example:publisher # Run publisher example
```

## 🆘 Troubleshooting

### MQTT Tidak Connect?
```bash
# Test koneksi ke Mosquitto
ping 10.109.10.15
telnet 10.109.10.15 1883

# Test dengan mosquitto_pub
mosquitto_pub -h 10.109.10.15 -t "erp/iot/test" -m "hello"
```

### Error Module Not Found?
```bash
rm -rf node_modules package-lock.json
npm install
cd client && rm -rf node_modules && npm install
```

### Port Already in Use?
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

Lihat **[DOKUMENTASI_LENGKAP.md](DOKUMENTASI_LENGKAP.md)** untuk troubleshooting lengkap!

## 📊 Features

✅ MQTT Integration (Mosquitto)  
✅ AI Analysis dengan Gemini  
✅ Real-time Dashboard  
✅ Data Visualization (Charts)  
✅ Historical Data Storage  
✅ REST API  
✅ Socket.IO Real-time Updates  

## 🔗 Resources

- **Dokumentasi**: [DOKUMENTASI_LENGKAP.md](DOKUMENTASI_LENGKAP.md)
- **Examples**: [examples/](examples/)
- **Gemini API**: https://makersuite.google.com/app/apikey

## 📝 License

ISC

---

**🎉 Siap digunakan!** Baca [DOKUMENTASI_LENGKAP.md](DOKUMENTASI_LENGKAP.md) untuk detail lengkap.

