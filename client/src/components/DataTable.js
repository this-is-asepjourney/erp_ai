import React from 'react';
import './DataTable.css';

function DataTable({ data, onRowClick }) {
  const formatTimestamp = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleString();
  };

  const formatData = (data) => {
    if (typeof data === 'object') {
      return JSON.stringify(data);
    }
    return String(data);
  };

  const truncate = (str, length = 50) => {
    if (str.length <= length) return str;
    return str.substring(0, length) + '...';
  };

  return (
    <div className="data-table-wrapper">
      {data.length === 0 ? (
        <div className="empty-state">
          <p>Waiting for IoT data...</p>
          <p className="empty-hint">Data will appear here when received via MQTT</p>
        </div>
      ) : (
        <table className="data-table">
          <thead>
            <tr>
              <th>Time</th>
              <th>Topic</th>
              <th>Data</th>
              <th>AI Summary</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {data.map((item, index) => (
              <tr 
                key={item.id || index} 
                onClick={() => onRowClick(item)}
                className="table-row"
              >
                <td className="time-cell">
                  {formatTimestamp(item.timestamp)}
                </td>
                <td className="topic-cell">
                  <span className="topic-tag">{item.topic}</span>
                </td>
                <td className="data-cell">
                  {truncate(formatData(item.data))}
                </td>
                <td className="summary-cell">
                  {item.summary ? truncate(item.summary, 60) : 'Processing...'}
                </td>
                <td className="status-cell">
                  {item.summary ? (
                    <span className="status-badge analyzed">Analyzed</span>
                  ) : (
                    <span className="status-badge pending">Pending</span>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default DataTable;

