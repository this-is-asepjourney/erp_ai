-- TimescaleDB Initialization Script
-- Database untuk IoT time-series data

-- Enable TimescaleDB extension
CREATE EXTENSION IF NOT EXISTS timescaledb;

-- Sensor Data Table
CREATE TABLE IF NOT EXISTS sensor_data (
    id SERIAL,
    sensor_id VARCHAR(50) NOT NULL,
    timestamp TIMESTAMPTZ NOT NULL,
    value DOUBLE PRECISION NOT NULL,
    unit VARCHAR(20),
    location VARCHAR(100),
    metadata JSONB,
    PRIMARY KEY (id, timestamp)
);

-- Convert to hypertable
SELECT create_hypertable('sensor_data', 'timestamp', if_not_exists => TRUE);

-- Create indexes
CREATE INDEX IF NOT EXISTS idx_sensor_id ON sensor_data (sensor_id, timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_location ON sensor_data (location, timestamp DESC);

-- Device Status Table
CREATE TABLE IF NOT EXISTS device_status (
    id SERIAL,
    device_id VARCHAR(50) NOT NULL,
    timestamp TIMESTAMPTZ NOT NULL,
    status VARCHAR(20) NOT NULL,
    ip_address VARCHAR(45),
    metadata JSONB,
    PRIMARY KEY (id, timestamp)
);

SELECT create_hypertable('device_status', 'timestamp', if_not_exists => TRUE);

-- Sensor Info Table (Regular table, not hypertable)
CREATE TABLE IF NOT EXISTS sensors (
    sensor_id VARCHAR(50) PRIMARY KEY,
    sensor_type VARCHAR(50) NOT NULL,
    location VARCHAR(100),
    unit VARCHAR(20),
    description TEXT,
    status VARCHAR(20) DEFAULT 'active',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Insert sample sensors
INSERT INTO sensors (sensor_id, sensor_type, location, unit, description) VALUES
    ('sensor_001', 'temperature', 'warehouse_1', '°C', 'Temperature sensor in warehouse 1'),
    ('sensor_002', 'humidity', 'warehouse_1', '%', 'Humidity sensor in warehouse 1'),
    ('sensor_003', 'pressure', 'production_1', 'bar', 'Pressure sensor in production line 1')
ON CONFLICT (sensor_id) DO NOTHING;

-- Create continuous aggregates for hourly averages
CREATE MATERIALIZED VIEW IF NOT EXISTS sensor_data_hourly
WITH (timescaledb.continuous) AS
SELECT 
    sensor_id,
    time_bucket('1 hour', timestamp) AS bucket,
    AVG(value) as avg_value,
    MIN(value) as min_value,
    MAX(value) as max_value,
    COUNT(*) as count
FROM sensor_data
GROUP BY sensor_id, bucket
WITH NO DATA;

-- Refresh policy
SELECT add_continuous_aggregate_policy('sensor_data_hourly',
    start_offset => INTERVAL '3 hours',
    end_offset => INTERVAL '1 hour',
    schedule_interval => INTERVAL '1 hour',
    if_not_exists => TRUE
);

-- Data retention policy (keep data for 90 days)
SELECT add_retention_policy('sensor_data', INTERVAL '90 days', if_not_exists => TRUE);

COMMIT;
