import React, { useState, useEffect } from 'react';
import { io } from 'socket.io-client';
import axios from 'axios';
import Dashboard from './components/Dashboard';
import './App.css';

function App() {
  const [socket, setSocket] = useState(null);
  const [connected, setConnected] = useState(false);
  const [iotData, setIotData] = useState([]);
  const [stats, setStats] = useState(null);

  useEffect(() => {
    // Connect to Socket.IO
    const newSocket = io('http://localhost:5000');
    
    newSocket.on('connect', () => {
      console.log('Connected to server');
      setConnected(true);
    });

    newSocket.on('disconnect', () => {
      console.log('Disconnected from server');
      setConnected(false);
    });

    newSocket.on('iot-data', (data) => {
      console.log('Received IoT data:', data);
      setIotData(prev => [data, ...prev].slice(0, 100)); // Keep last 100 entries
    });

    setSocket(newSocket);

    // Load initial data
    loadInitialData();
    loadStats();

    // Refresh stats every 30 seconds
    const statsInterval = setInterval(loadStats, 30000);

    return () => {
      newSocket.close();
      clearInterval(statsInterval);
    };
  }, []);

  const loadInitialData = async () => {
    try {
      const response = await axios.get('/api/iot-data?limit=50');
      if (response.data.success) {
        setIotData(response.data.data);
      }
    } catch (error) {
      console.error('Error loading initial data:', error);
    }
  };

  const loadStats = async () => {
    try {
      const response = await axios.get('/api/statistics');
      if (response.data.success) {
        setStats(response.data.stats);
      }
    } catch (error) {
      console.error('Error loading stats:', error);
    }
  };

  return (
    <div className="App">
      <Dashboard 
        connected={connected}
        iotData={iotData}
        stats={stats}
      />
    </div>
  );
}

export default App;

