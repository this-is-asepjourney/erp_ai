import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

function DataChart({ data }) {
  const chartData = data.map((item, index) => {
    const dataObj = item.data || {};
    const time = new Date(item.timestamp).toLocaleTimeString();
    
    // Extract numeric values from data
    const numericData = { time, name: time };
    
    Object.keys(dataObj).forEach(key => {
      const value = dataObj[key];
      if (typeof value === 'number') {
        numericData[key] = value;
      }
    });
    
    return numericData;
  });

  // Get all numeric keys
  const keys = chartData.length > 0 
    ? Object.keys(chartData[0]).filter(k => k !== 'time' && k !== 'name')
    : [];

  const colors = ['#667eea', '#764ba2', '#f093fb', '#4facfe', '#00f2fe', '#43e97b'];

  if (keys.length === 0) {
    return (
      <div style={{ textAlign: 'center', padding: '2rem', color: '#666' }}>
        No numeric data available for charting
      </div>
    );
  }

  return (
    <ResponsiveContainer width="100%" height={300}>
      <LineChart data={chartData}>
        <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
        <XAxis 
          dataKey="time" 
          stroke="#666"
          style={{ fontSize: '0.85rem' }}
        />
        <YAxis 
          stroke="#666"
          style={{ fontSize: '0.85rem' }}
        />
        <Tooltip 
          contentStyle={{
            background: 'white',
            border: '1px solid #e5e7eb',
            borderRadius: '8px',
            boxShadow: '0 4px 6px rgba(0,0,0,0.1)'
          }}
        />
        <Legend />
        {keys.map((key, index) => (
          <Line
            key={key}
            type="monotone"
            dataKey={key}
            stroke={colors[index % colors.length]}
            strokeWidth={2}
            dot={{ fill: colors[index % colors.length], r: 4 }}
            activeDot={{ r: 6 }}
          />
        ))}
      </LineChart>
    </ResponsiveContainer>
  );
}

export default DataChart;

