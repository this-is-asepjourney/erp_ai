import React, { useState } from 'react';
import { Activity, Database, Wifi, WifiOff, TrendingUp, AlertCircle } from 'lucide-react';
import DataTable from './DataTable';
import StatCard from './StatCard';
import DataChart from './DataChart';
import './Dashboard.css';

function Dashboard({ connected, iotData, stats }) {
  const [selectedData, setSelectedData] = useState(null);

  const getNumericData = () => {
    return iotData
      .filter(item => item.data && typeof item.data === 'object')
      .slice(0, 20)
      .reverse();
  };

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <div className="header-content">
          <h1>
            <Activity className="header-icon" />
            ERP AI Dashboard
          </h1>
          <div className="connection-status">
            {connected ? (
              <>
                <Wifi className="status-icon connected" />
                <span className="status-text connected">Connected</span>
              </>
            ) : (
              <>
                <WifiOff className="status-icon disconnected" />
                <span className="status-text disconnected">Disconnected</span>
              </>
            )}
          </div>
        </div>
      </header>

      <main className="dashboard-main">
        <div className="stats-grid">
          <StatCard
            icon={<Database />}
            title="Total Messages"
            value={stats?.total_messages || 0}
            color="#667eea"
          />
          <StatCard
            icon={<TrendingUp />}
            title="Unique Topics"
            value={stats?.unique_topics || 0}
            color="#764ba2"
          />
          <StatCard
            icon={<Activity />}
            title="AI Analyzed"
            value={stats?.analyzed_messages || 0}
            color="#f093fb"
          />
          <StatCard
            icon={<AlertCircle />}
            title="Latest Data"
            value={iotData.length > 0 ? 'Live' : 'Waiting'}
            color="#4facfe"
          />
        </div>

        {getNumericData().length > 0 && (
          <div className="chart-container">
            <h2 className="section-title">Data Trends</h2>
            <DataChart data={getNumericData()} />
          </div>
        )}

        <div className="table-container">
          <h2 className="section-title">IoT Data Stream</h2>
          <DataTable 
            data={iotData} 
            onRowClick={setSelectedData}
          />
        </div>

        {selectedData && (
          <div className="modal-overlay" onClick={() => setSelectedData(null)}>
            <div className="modal-content" onClick={(e) => e.stopPropagation()}>
              <div className="modal-header">
                <h3>Data Details</h3>
                <button 
                  className="modal-close"
                  onClick={() => setSelectedData(null)}
                >
                  ×
                </button>
              </div>
              <div className="modal-body">
                <div className="detail-section">
                  <h4>Topic</h4>
                  <p className="topic-badge">{selectedData.topic}</p>
                </div>

                <div className="detail-section">
                  <h4>Raw Data</h4>
                  <pre className="code-block">
                    {JSON.stringify(selectedData.data, null, 2)}
                  </pre>
                </div>

                {selectedData.summary && (
                  <div className="detail-section">
                    <h4>AI Analysis</h4>
                    <div className="analysis-content">
                      <div className="analysis-item">
                        <strong>Summary:</strong>
                        <p>{selectedData.summary}</p>
                      </div>

                      {selectedData.insights && selectedData.insights.length > 0 && (
                        <div className="analysis-item">
                          <strong>Insights:</strong>
                          <ul>
                            {selectedData.insights.map((insight, idx) => (
                              <li key={idx}>{insight}</li>
                            ))}
                          </ul>
                        </div>
                      )}

                      {selectedData.anomalies && selectedData.anomalies.length > 0 && (
                        <div className="analysis-item anomaly">
                          <strong>Anomalies:</strong>
                          <ul>
                            {selectedData.anomalies.map((anomaly, idx) => (
                              <li key={idx}>{anomaly}</li>
                            ))}
                          </ul>
                        </div>
                      )}

                      {selectedData.recommendations && selectedData.recommendations.length > 0 && (
                        <div className="analysis-item">
                          <strong>Recommendations:</strong>
                          <ul>
                            {selectedData.recommendations.map((rec, idx) => (
                              <li key={idx}>{rec}</li>
                            ))}
                          </ul>
                        </div>
                      )}
                    </div>
                  </div>
                )}

                <div className="detail-section">
                  <h4>Timestamp</h4>
                  <p>{new Date(selectedData.timestamp).toLocaleString()}</p>
                </div>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default Dashboard;

