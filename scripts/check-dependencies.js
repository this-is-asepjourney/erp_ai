#!/usr/bin/env node

/**
 * Dependency Checker Script
 * Checks if all required dependencies are installed
 */

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

console.log('🔍 Checking ERP AI Dependencies...\n');

let hasErrors = false;

// Check Node.js version
console.log('1️⃣ Checking Node.js version...');
try {
  const nodeVersion = process.version;
  const majorVersion = parseInt(nodeVersion.slice(1).split('.')[0]);
  
  if (majorVersion >= 14) {
    console.log(`   ✅ Node.js ${nodeVersion} (OK)`);
  } else {
    console.log(`   ❌ Node.js ${nodeVersion} (Requires v14 or higher)`);
    hasErrors = true;
  }
} catch (error) {
  console.log('   ❌ Node.js not found');
  hasErrors = true;
}

// Check npm
console.log('\n2️⃣ Checking npm...');
try {
  const npmVersion = execSync('npm --version', { encoding: 'utf-8' }).trim();
  console.log(`   ✅ npm ${npmVersion} (OK)`);
} catch (error) {
  console.log('   ❌ npm not found');
  hasErrors = true;
}

// Check backend node_modules
console.log('\n3️⃣ Checking backend dependencies...');
const backendNodeModules = path.join(__dirname, '..', 'node_modules');
if (fs.existsSync(backendNodeModules)) {
  console.log('   ✅ Backend dependencies installed');
} else {
  console.log('   ❌ Backend dependencies not installed');
  console.log('      Run: npm install');
  hasErrors = true;
}

// Check frontend node_modules
console.log('\n4️⃣ Checking frontend dependencies...');
const frontendNodeModules = path.join(__dirname, '..', 'client', 'node_modules');
if (fs.existsSync(frontendNodeModules)) {
  console.log('   ✅ Frontend dependencies installed');
} else {
  console.log('   ❌ Frontend dependencies not installed');
  console.log('      Run: cd client && npm install');
  hasErrors = true;
}

// Check .env file
console.log('\n5️⃣ Checking configuration...');
const envFile = path.join(__dirname, '..', '.env');
if (fs.existsSync(envFile)) {
  console.log('   ✅ .env file exists');
  
  // Check if Gemini API key is set
  const envContent = fs.readFileSync(envFile, 'utf-8');
  if (envContent.includes('your_gemini_api_key_here') || !envContent.includes('GEMINI_API_KEY=')) {
    console.log('   ⚠️  Gemini API key not configured');
    console.log('      Get your key from: https://makersuite.google.com/app/apikey');
  } else {
    console.log('   ✅ Gemini API key configured');
  }
} else {
  console.log('   ❌ .env file not found');
  console.log('      Run: cp .env.example .env');
  console.log('      Or: node scripts/setup.js');
  hasErrors = true;
}

// Check data directory
console.log('\n6️⃣ Checking data directory...');
const dataDir = path.join(__dirname, '..', 'data');
if (fs.existsSync(dataDir)) {
  console.log('   ✅ Data directory exists');
} else {
  console.log('   ⚠️  Data directory not found (will be created automatically)');
}

// Summary
console.log('\n' + '='.repeat(50));
if (hasErrors) {
  console.log('❌ Some dependencies are missing or misconfigured');
  console.log('\n📝 Quick fix:');
  console.log('   npm run setup');
  console.log('   node scripts/setup.js');
  process.exit(1);
} else {
  console.log('✅ All dependencies are installed and configured!');
  console.log('\n🚀 You can now run:');
  console.log('   npm run dev:all');
  console.log('\n📊 Dashboard will be available at:');
  console.log('   http://localhost:3000');
}
console.log('='.repeat(50) + '\n');

