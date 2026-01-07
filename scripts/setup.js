#!/usr/bin/env node

/**
 * Setup Script for ERP AI
 * Automates initial setup process
 */

const fs = require('fs');
const path = require('path');
const readline = require('readline');

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

console.log('🚀 ERP AI Setup Wizard\n');
console.log('This wizard will help you set up your ERP AI system.\n');

// Check if .env exists
const envPath = path.join(__dirname, '..', '.env');
const envExamplePath = path.join(__dirname, '..', '.env.example');

if (fs.existsSync(envPath)) {
  console.log('⚠️  .env file already exists!');
  rl.question('Do you want to overwrite it? (y/N): ', (answer) => {
    if (answer.toLowerCase() === 'y') {
      runSetup();
    } else {
      console.log('Setup cancelled. Existing .env file preserved.');
      rl.close();
    }
  });
} else {
  runSetup();
}

function runSetup() {
  console.log('\n📝 Let\'s configure your environment...\n');
  
  const config = {};
  
  // Ask for Gemini API Key
  rl.question('Enter your Gemini API Key (get it from https://makersuite.google.com/app/apikey): ', (apiKey) => {
    config.GEMINI_API_KEY = apiKey || 'your_gemini_api_key_here';
    
    // Ask for MQTT Broker
    rl.question('MQTT Broker URL (press Enter for default: mqtt://broker.emqx.io): ', (broker) => {
      config.MQTT_BROKER_URL = broker || 'mqtt://broker.emqx.io';
      
      // Ask for MQTT Topic
      rl.question('MQTT Topic pattern (press Enter for default: erp/iot/#): ', (topic) => {
        config.MQTT_TOPIC = topic || 'erp/iot/#';
        
        // Ask for Port
        rl.question('Server Port (press Enter for default: 5000): ', (port) => {
          config.PORT = port || '5000';
          
          // Create .env file
          createEnvFile(config);
          
          console.log('\n✅ Configuration saved to .env file!');
          console.log('\n📦 Next steps:');
          console.log('   1. Install dependencies: npm run setup');
          console.log('   2. Start the application: npm run dev:all');
          console.log('   3. Open dashboard: http://localhost:3000');
          console.log('\n🎉 Setup complete! Happy coding!\n');
          
          rl.close();
        });
      });
    });
  });
}

function createEnvFile(config) {
  const envContent = `# Gemini AI Configuration
GEMINI_API_KEY=${config.GEMINI_API_KEY}

# MQTT Broker Configuration
MQTT_BROKER_URL=${config.MQTT_BROKER_URL}
MQTT_PORT=1883
MQTT_TOPIC=${config.MQTT_TOPIC}

# Server Configuration
PORT=${config.PORT}
NODE_ENV=development

# Database
DB_PATH=./data/erp.db
`;

  fs.writeFileSync(envPath, envContent);
}

