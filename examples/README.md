# Examples - ERP AI

Folder ini berisi contoh-contoh penggunaan sistem ERP AI.

## 📁 File Examples

### 1. mqtt-publisher-example.js
Contoh cara mengirim data dari IoT device ke sistem via MQTT.

**Cara menggunakan:**
```bash
node examples/mqtt-publisher-example.js
```

**Fitur:**
- Simulasi sensor readings (temperature, humidity, pressure, light)
- Auto-publish setiap 5 detik
- Include device info dan metadata
- Graceful shutdown dengan Ctrl+C

**Kustomisasi:**
```javascript
const config = {
  broker: 'mqtt://your-broker-url',
  topic: 'your/custom/topic',
  interval: 10000 // 10 detik
};
```

### 2. api-client-example.js
Contoh cara menggunakan REST API dari aplikasi lain.

**Cara menggunakan:**
```bash
node examples/api-client-example.js
```

**Fitur:**
- Health check
- Get IoT data
- Get statistics
- AI analysis
- Get data by ID

**Integrasi ke aplikasi:**
```javascript
const ERPAIClient = require('./examples/api-client-example');

const client = new ERPAIClient('http://localhost:5000/api');
const data = await client.getIoTData(10);
```

## 🔧 Setup

Pastikan dependencies sudah terinstall:
```bash
npm install mqtt axios
```

Pastikan server ERP AI sudah running:
```bash
npm run dev
```

## 💡 Use Cases

### Use Case 1: Real IoT Device
Gunakan `mqtt-publisher-example.js` sebagai template untuk:
- ESP32/ESP8266 dengan Node.js
- Raspberry Pi sensor monitoring
- Industrial IoT gateway

### Use Case 2: System Integration
Gunakan `api-client-example.js` untuk:
- Integrasi dengan ERP existing
- Dashboard custom
- Mobile app backend
- Third-party integrations

### Use Case 3: Testing & Development
Gunakan kedua file untuk:
- Load testing
- Development testing
- Demo purposes
- Training materials

## 📝 Custom Examples

Anda bisa membuat example sendiri dengan struktur:

```javascript
// my-custom-example.js
const mqtt = require('mqtt');
const ERPAIClient = require('./api-client-example');

async function myCustomLogic() {
  // Your custom implementation
}

myCustomLogic();
```

## 🆘 Troubleshooting

**MQTT connection failed:**
- Cek broker URL
- Pastikan port tidak diblock firewall
- Coba public broker: `mqtt://test.mosquitto.org`

**API calls failed:**
- Pastikan server running di port 5000
- Cek network connectivity
- Lihat server logs untuk error details

**No data appearing:**
- Pastikan MQTT topic match dengan config server
- Cek server logs untuk incoming messages
- Verify Gemini API key configured

## 🚀 Next Steps

1. Customize examples untuk use case Anda
2. Implement error handling yang robust
3. Add authentication jika deploy production
4. Monitor performance dan optimize

Happy coding! 🎉

