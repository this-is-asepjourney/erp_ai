const sqlite3 = require('sqlite3').verbose();
const path = require('path');
const fs = require('fs');

class DatabaseService {
  constructor() {
    this.db = null;
    this.dbPath = process.env.DB_PATH || './data/erp.db';
  }

  initDatabase() {
    // Ensure data directory exists
    const dir = path.dirname(this.dbPath);
    if (!fs.existsSync(dir)) {
      fs.mkdirSync(dir, { recursive: true });
    }

    this.db = new sqlite3.Database(this.dbPath, (err) => {
      if (err) {
        console.error('Database connection error:', err);
      } else {
        console.log('💾 Connected to SQLite database');
        this.createTables();
      }
    });
  }

  createTables() {
    this.db.serialize(() => {
      // IoT Data Table
      this.db.run(`
        CREATE TABLE IF NOT EXISTS iot_data (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          topic TEXT NOT NULL,
          data TEXT NOT NULL,
          timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
      `);

      // AI Analysis Table
      this.db.run(`
        CREATE TABLE IF NOT EXISTS ai_analysis (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          data_id INTEGER,
          summary TEXT,
          insights TEXT,
          anomalies TEXT,
          recommendations TEXT,
          timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
          FOREIGN KEY (data_id) REFERENCES iot_data(id)
        )
      `);

      // Create indexes for better performance
      this.db.run(`
        CREATE INDEX IF NOT EXISTS idx_iot_timestamp 
        ON iot_data(timestamp DESC)
      `);

      this.db.run(`
        CREATE INDEX IF NOT EXISTS idx_iot_topic 
        ON iot_data(topic)
      `);

      console.log('✅ Database tables initialized');
    });
  }

  saveIoTData(topic, data) {
    return new Promise((resolve, reject) => {
      const dataString = typeof data === 'string' ? data : JSON.stringify(data);
      
      this.db.run(
        'INSERT INTO iot_data (topic, data) VALUES (?, ?)',
        [topic, dataString],
        function(err) {
          if (err) {
            reject(err);
          } else {
            resolve(this.lastID);
          }
        }
      );
    });
  }

  saveAIAnalysis(dataId, analysis) {
    return new Promise((resolve, reject) => {
      this.db.run(
        `INSERT INTO ai_analysis (data_id, summary, insights, anomalies, recommendations) 
         VALUES (?, ?, ?, ?, ?)`,
        [
          dataId,
          analysis.summary || '',
          JSON.stringify(analysis.insights || []),
          JSON.stringify(analysis.anomalies || []),
          JSON.stringify(analysis.recommendations || [])
        ],
        function(err) {
          if (err) {
            reject(err);
          } else {
            resolve(this.lastID);
          }
        }
      );
    });
  }

  getRecentIoTData(limit = 50) {
    return new Promise((resolve, reject) => {
      this.db.all(
        `SELECT 
           d.id, d.topic, d.data, d.timestamp,
           a.summary, a.insights, a.anomalies, a.recommendations
         FROM iot_data d
         LEFT JOIN ai_analysis a ON d.id = a.data_id
         ORDER BY d.timestamp DESC
         LIMIT ?`,
        [limit],
        (err, rows) => {
          if (err) {
            reject(err);
          } else {
            const formatted = rows.map(row => ({
              ...row,
              data: this.tryParseJSON(row.data),
              insights: this.tryParseJSON(row.insights),
              anomalies: this.tryParseJSON(row.anomalies),
              recommendations: this.tryParseJSON(row.recommendations)
            }));
            resolve(formatted);
          }
        }
      );
    });
  }

  getIoTDataById(id) {
    return new Promise((resolve, reject) => {
      this.db.get(
        `SELECT 
           d.id, d.topic, d.data, d.timestamp,
           a.summary, a.insights, a.anomalies, a.recommendations
         FROM iot_data d
         LEFT JOIN ai_analysis a ON d.id = a.data_id
         WHERE d.id = ?`,
        [id],
        (err, row) => {
          if (err) {
            reject(err);
          } else if (row) {
            resolve({
              ...row,
              data: this.tryParseJSON(row.data),
              insights: this.tryParseJSON(row.insights),
              anomalies: this.tryParseJSON(row.anomalies),
              recommendations: this.tryParseJSON(row.recommendations)
            });
          } else {
            resolve(null);
          }
        }
      );
    });
  }

  getStatistics() {
    return new Promise((resolve, reject) => {
      this.db.all(
        `SELECT 
           COUNT(DISTINCT d.id) as total_messages,
           COUNT(DISTINCT d.topic) as unique_topics,
           COUNT(DISTINCT a.id) as analyzed_messages,
           MIN(d.timestamp) as first_message,
           MAX(d.timestamp) as last_message
         FROM iot_data d
         LEFT JOIN ai_analysis a ON d.id = a.data_id`,
        (err, rows) => {
          if (err) {
            reject(err);
          } else {
            resolve(rows[0]);
          }
        }
      );
    });
  }

  tryParseJSON(str) {
    try {
      return str ? JSON.parse(str) : null;
    } catch {
      return str;
    }
  }

  close() {
    if (this.db) {
      this.db.close();
    }
  }
}

module.exports = new DatabaseService();

