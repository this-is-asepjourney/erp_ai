require('dotenv').config();
const express = require('express');
const http = require('http');
const socketIo = require('socket.io');
const cors = require('cors');
const bodyParser = require('body-parser');

const mqttService = require('./services/mqttService');
const aiService = require('./services/aiService');
const dbService = require('./services/dbService');

const app = express();
const server = http.createServer(app);
const io = socketIo(server, {
  cors: {
    origin: "http://localhost:3000",
    methods: ["GET", "POST"]
  }
});

// Middleware
app.use(cors());
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// Initialize Database
dbService.initDatabase();

// Socket.IO Connection
io.on('connection', (socket) => {
  console.log('Client connected:', socket.id);
  
  socket.on('disconnect', () => {
    console.log('Client disconnected:', socket.id);
  });
});

// MQTT Message Handler
mqttService.onMessage(async (topic, message) => {
  console.log(`Received MQTT message on ${topic}:`, message);
  
  try {
    // Save raw data to database
    const dataId = await dbService.saveIoTData(topic, message);
    
    // Process with AI
    const aiAnalysis = await aiService.analyzeIoTData(topic, message);
    
    // Save AI analysis
    await dbService.saveAIAnalysis(dataId, aiAnalysis);
    
    // Emit to connected clients
    io.emit('iot-data', {
      id: dataId,
      topic,
      data: message,
      analysis: aiAnalysis,
      timestamp: new Date().toISOString()
    });
    
  } catch (error) {
    console.error('Error processing MQTT message:', error);
  }
});

// API Routes
app.get('/api/health', (req, res) => {
  res.json({ 
    status: 'OK', 
    mqtt: mqttService.isConnected(),
    timestamp: new Date().toISOString()
  });
});

app.get('/api/iot-data', async (req, res) => {
  try {
    const limit = parseInt(req.query.limit) || 50;
    const data = await dbService.getRecentIoTData(limit);
    res.json({ success: true, data });
  } catch (error) {
    res.status(500).json({ success: false, error: error.message });
  }
});

app.get('/api/iot-data/:id', async (req, res) => {
  try {
    const data = await dbService.getIoTDataById(req.params.id);
    if (data) {
      res.json({ success: true, data });
    } else {
      res.status(404).json({ success: false, error: 'Data not found' });
    }
  } catch (error) {
    res.status(500).json({ success: false, error: error.message });
  }
});

app.post('/api/analyze', async (req, res) => {
  try {
    const { topic, data } = req.body;
    const analysis = await aiService.analyzeIoTData(topic, data);
    res.json({ success: true, analysis });
  } catch (error) {
    res.status(500).json({ success: false, error: error.message });
  }
});

app.get('/api/statistics', async (req, res) => {
  try {
    const stats = await dbService.getStatistics();
    res.json({ success: true, stats });
  } catch (error) {
    res.status(500).json({ success: false, error: error.message });
  }
});

// Start Server
const PORT = process.env.PORT || 5000;
server.listen(PORT, () => {
  console.log(`🚀 ERP AI Server running on port ${PORT}`);
  console.log(`📡 MQTT Broker: ${process.env.MQTT_BROKER_URL}`);
  console.log(`🤖 AI Engine: Gemini AI`);
});

