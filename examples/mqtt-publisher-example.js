/**
 * Contoh MQTT Publisher untuk IoT Device Simulation
 * 
 * File ini menunjukkan cara mengirim data dari IoT device ke sistem ERP AI
 */

const mqtt = require('mqtt');
require('dotenv').config();

// Konfigurasi
const config = {
  broker: process.env.MQTT_BROKER_URL || 'mqtt://10.109.10.15',
  topic: process.env.MQTT_TOPIC?.replace('/#', '/sensor1') || 'erp/iot/sensor1',
  interval: 5000 // Kirim data setiap 5 detik
};

// Connect ke MQTT Broker
const client = mqtt.connect(config.broker);

console.log('🔌 Connecting to MQTT Broker...');

client.on('connect', () => {
  console.log('✅ Connected to MQTT Broker');
  console.log(`📡 Publishing to topic: ${config.topic}`);
  console.log('');
  
  // Kirim data pertama
  publishSensorData();
  
  // Set interval untuk kirim data berkala
  setInterval(publishSensorData, config.interval);
});

client.on('error', (error) => {
  console.error('❌ MQTT Error:', error.message);
});

// Function untuk generate dan publish sensor data
function publishSensorData() {
  // Simulate sensor readings
  const sensorData = {
    // Sensor measurements
    temperature: generateValue(20, 30, 1),    // 20-30°C
    humidity: generateValue(40, 70, 1),       // 40-70%
    pressure: generateValue(1000, 1020, 1),   // 1000-1020 hPa
    light: Math.floor(Math.random() * 1000),  // 0-1000 lux
    
    // Device info
    device_id: 'SENSOR_001',
    device_type: 'environmental_sensor',
    location: 'Warehouse A - Zone 1',
    
    // Status info
    battery: generateValue(60, 100, 0),       // 60-100%
    signal_strength: generateValue(-80, -40, 0), // dBm
    status: 'active',
    
    // Metadata
    firmware_version: '1.2.3',
    timestamp: new Date().toISOString()
  };
  
  // Publish ke MQTT
  client.publish(config.topic, JSON.stringify(sensorData), (err) => {
    if (err) {
      console.error('❌ Publish failed:', err.message);
    } else {
      console.log(`📤 [${new Date().toLocaleTimeString()}] Data published:`);
      console.log(`   🌡️  Temperature: ${sensorData.temperature}°C`);
      console.log(`   💧 Humidity: ${sensorData.humidity}%`);
      console.log(`   📊 Pressure: ${sensorData.pressure} hPa`);
      console.log(`   💡 Light: ${sensorData.light} lux`);
      console.log(`   🔋 Battery: ${sensorData.battery}%`);
      console.log('');
    }
  });
}

// Helper function untuk generate random value dengan decimal places
function generateValue(min, max, decimals) {
  const value = Math.random() * (max - min) + min;
  return parseFloat(value.toFixed(decimals));
}

// Handle graceful shutdown
process.on('SIGINT', () => {
  console.log('\n\n👋 Shutting down...');
  client.end();
  process.exit(0);
});

// Export untuk digunakan sebagai module
module.exports = { publishSensorData };

