/**
 * Contoh API Client untuk Integrasi dengan ERP AI
 * 
 * File ini menunjukkan cara menggunakan REST API dari sistem lain
 */

const axios = require('axios');

// Base URL API
const API_BASE_URL = 'http://localhost:5000/api';

// API Client Class
class ERPAIClient {
  constructor(baseURL = API_BASE_URL) {
    this.baseURL = baseURL;
    this.client = axios.create({
      baseURL: this.baseURL,
      timeout: 10000,
      headers: {
        'Content-Type': 'application/json'
      }
    });
  }

  // Health Check
  async checkHealth() {
    try {
      const response = await this.client.get('/health');
      return response.data;
    } catch (error) {
      throw new Error(`Health check failed: ${error.message}`);
    }
  }

  // Get Recent IoT Data
  async getIoTData(limit = 50) {
    try {
      const response = await this.client.get('/iot-data', {
        params: { limit }
      });
      return response.data;
    } catch (error) {
      throw new Error(`Failed to get IoT data: ${error.message}`);
    }
  }

  // Get Specific IoT Data by ID
  async getIoTDataById(id) {
    try {
      const response = await this.client.get(`/iot-data/${id}`);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to get IoT data by ID: ${error.message}`);
    }
  }

  // Analyze Data with AI
  async analyzeData(topic, data) {
    try {
      const response = await this.client.post('/analyze', {
        topic,
        data
      });
      return response.data;
    } catch (error) {
      throw new Error(`Failed to analyze data: ${error.message}`);
    }
  }

  // Get Statistics
  async getStatistics() {
    try {
      const response = await this.client.get('/statistics');
      return response.data;
    } catch (error) {
      throw new Error(`Failed to get statistics: ${error.message}`);
    }
  }
}

// Example Usage
async function main() {
  const client = new ERPAIClient();

  console.log('🚀 ERP AI API Client Example\n');

  try {
    // 1. Health Check
    console.log('1️⃣ Checking system health...');
    const health = await client.checkHealth();
    console.log('✅ System Status:', health);
    console.log('');

    // 2. Get Statistics
    console.log('2️⃣ Getting statistics...');
    const stats = await client.getStatistics();
    console.log('📊 Statistics:', stats);
    console.log('');

    // 3. Get Recent IoT Data
    console.log('3️⃣ Getting recent IoT data (limit 5)...');
    const iotData = await client.getIoTData(5);
    console.log(`📡 Found ${iotData.data.length} records`);
    
    if (iotData.data.length > 0) {
      console.log('\nLatest data:');
      const latest = iotData.data[0];
      console.log('  Topic:', latest.topic);
      console.log('  Data:', latest.data);
      console.log('  Summary:', latest.summary);
      console.log('  Timestamp:', latest.timestamp);
    }
    console.log('');

    // 4. Analyze Custom Data
    console.log('4️⃣ Analyzing custom data...');
    const customData = {
      temperature: 35,
      humidity: 80,
      note: 'High temperature alert'
    };
    
    const analysis = await client.analyzeData('erp/iot/test', customData);
    console.log('🤖 AI Analysis:', analysis);
    console.log('');

    // 5. Get Specific Data by ID
    if (iotData.data.length > 0) {
      const firstId = iotData.data[0].id;
      console.log(`5️⃣ Getting data by ID (${firstId})...`);
      const specificData = await client.getIoTDataById(firstId);
      console.log('📄 Data Details:', specificData);
    }

  } catch (error) {
    console.error('❌ Error:', error.message);
  }
}

// Run example if executed directly
if (require.main === module) {
  main();
}

// Export for use as module
module.exports = ERPAIClient;

