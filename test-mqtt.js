/**
 * MQTT Test Script
 * Script untuk mengirim data test ke MQTT broker
 * 
 * Cara menggunakan:
 * 1. npm install mqtt (jika belum)
 * 2. node test-mqtt.js
 */

const mqtt = require('mqtt');
require('dotenv').config();

// Konfigurasi MQTT
const BROKER_URL = process.env.MQTT_BROKER_URL || 'mqtt://10.109.10.15';
const TOPIC = process.env.MQTT_TOPIC?.replace('/#', '/sensor1') || 'erp/iot/sensor1';

console.log('🚀 Starting MQTT Test Script...');
console.log(`📡 Broker: ${BROKER_URL}`);
console.log(`📬 Topic: ${TOPIC}`);

// Connect ke MQTT broker
const client = mqtt.connect(BROKER_URL, {
  clientId: `test_client_${Math.random().toString(16).substr(2, 8)}`,
  clean: true,
  connectTimeout: 4000,
  reconnectPeriod: 1000,
});

// Event: Connected
client.on('connect', () => {
  console.log('✅ Connected to MQTT broker\n');
  console.log('Sending test data every 5 seconds...');
  console.log('Press Ctrl+C to stop\n');
  
  // Kirim data pertama langsung
  sendTestData();
  
  // Kirim data setiap 5 detik
  setInterval(() => {
    sendTestData();
  }, 5000);
});

// Event: Error
client.on('error', (error) => {
  console.error('❌ MQTT Error:', error.message);
});

// Event: Offline
client.on('offline', () => {
  console.log('⚠️ MQTT client offline');
});

// Event: Reconnect
client.on('reconnect', () => {
  console.log('🔄 Reconnecting to MQTT broker...');
});

// Function untuk generate dan kirim test data
function sendTestData() {
  const data = {
    temperature: parseFloat((Math.random() * 10 + 20).toFixed(2)), // 20-30°C
    humidity: parseFloat((Math.random() * 30 + 40).toFixed(2)),    // 40-70%
    pressure: parseFloat((Math.random() * 20 + 1000).toFixed(2)),  // 1000-1020 hPa
    light: Math.floor(Math.random() * 1000),                       // 0-1000 lux
    device_id: 'sensor_001',
    location: 'Warehouse A',
    battery: Math.floor(Math.random() * 40 + 60),                  // 60-100%
    status: 'active',
    timestamp: new Date().toISOString()
  };
  
  // Publish ke MQTT
  client.publish(TOPIC, JSON.stringify(data), (err) => {
    if (err) {
      console.error('❌ Publish error:', err.message);
    } else {
      console.log(`📤 [${new Date().toLocaleTimeString()}] Published:`, {
        temp: data.temperature + '°C',
        humidity: data.humidity + '%',
        pressure: data.pressure + ' hPa',
        light: data.light + ' lux',
        battery: data.battery + '%'
      });
    }
  });
}

// Handle Ctrl+C
process.on('SIGINT', () => {
  console.log('\n\n👋 Stopping test script...');
  client.end();
  process.exit();
});

