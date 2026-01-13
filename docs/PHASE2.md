# Phase 2 - Implementation Roadmap

## 📋 Overview

Phase 2 fokus pada implementasi lengkap backend, integrasi semua services, dan AI capabilities.

## 🎯 Goals

1. ✅ Backend FastAPI fully functional
2. ✅ MQTT → Database pipeline working
3. ✅ Gemini AI integration
4. ✅ Node-RED flows operational
5. ✅ Grafana dashboards created
6. ✅ End-to-end testing

## 📝 Task Breakdown

### 2.1 Backend Core Implementation (Priority: HIGH)

#### 2.1.1 Database Connections
- [ ] Initialize TimescaleDB connection pool
- [ ] Initialize MySQL connection pool
- [ ] Add connection health checks
- [ ] Implement reconnection logic
- [ ] Add database connection middleware

**Files to modify:**
- `backend/app/main.py` - Add startup/shutdown events
- `backend/app/services/timescale_service.py` - Add connection pooling
- `backend/app/services/mysql_service.py` - Add connection pooling

#### 2.1.2 MQTT Integration
- [ ] Initialize MQTT client on startup
- [ ] Subscribe to IoT topics
- [ ] Implement message handler
- [ ] Store sensor data to TimescaleDB
- [ ] Add error handling and retry logic

**Files to modify:**
- `backend/app/main.py` - Initialize MQTT on startup
- `backend/app/services/mqtt_service.py` - Enhance message handling
- Create: `backend/app/services/iot_processor.py` - Process IoT messages

#### 2.1.3 API Implementation
**IoT Endpoints:**
- [ ] Implement `GET /api/iot/sensors` - List all sensors
- [ ] Implement `GET /api/iot/sensors/{id}/data` - Get sensor data
- [ ] Implement `GET /api/iot/sensors/{id}/latest` - Get latest reading
- [ ] Implement `GET /api/iot/devices` - List devices
- [ ] Implement `POST /api/iot/publish` - Publish MQTT message

**ERP Endpoints:**
- [ ] Implement `GET /api/erp/orders` - Get orders with filters
- [ ] Implement `GET /api/erp/orders/{id}` - Get order detail
- [ ] Implement `POST /api/erp/orders` - Create order
- [ ] Implement `GET /api/erp/inventory` - Get inventory
- [ ] Implement `GET /api/erp/production` - Get production data
- [ ] Implement `GET /api/erp/kpi` - Calculate KPIs

**Files to modify:**
- `backend/app/api/iot.py` - Complete implementations
- `backend/app/api/erp.py` - Complete implementations

---

### 2.2 AI Integration (Priority: HIGH)

#### 2.2.1 Gemini Setup
- [ ] Configure Gemini API credentials
- [ ] Create prompt templates
- [ ] Implement context building
- [ ] Add response parsing
- [ ] Implement caching for repeated queries

**Files to modify:**
- `backend/app/services/gemini_service.py` - Complete implementation
- Create: `backend/app/services/prompt_templates.py` - AI prompts
- Create: `backend/app/services/context_builder.py` - Build context from data

#### 2.2.2 AI Endpoints
- [ ] Implement `POST /api/ai/chat` - Chat with context
- [ ] Implement `POST /api/ai/analyze` - Analyze data
- [ ] Implement `GET /api/ai/insights` - Get insights
- [ ] Implement `GET /api/ai/summary` - Generate summary
- [ ] Implement `POST /api/ai/recommend` - Get recommendations

**Files to modify:**
- `backend/app/api/ai.py` - Complete implementations

#### 2.2.3 Data Processing for AI
- [ ] Implement data aggregation
- [ ] Create statistical summaries
- [ ] Detect anomalies
- [ ] Calculate trends
- [ ] Prepare data for AI prompts

**Files to modify:**
- `backend/app/services/data_processor.py` - Enhance processing

---

### 2.3 Node-RED Flows (Priority: MEDIUM)

#### 2.3.1 MQTT to TimescaleDB Flow
- [ ] Create MQTT input node
- [ ] Add JSON parser
- [ ] Add data validation
- [ ] Add timestamp handling
- [ ] Create TimescaleDB insert function
- [ ] Add error handling

**Flow Structure:**
```
MQTT In → JSON Parse → Validate → Transform → TimescaleDB Insert → Debug
                           ↓
                        Error Handler
```

#### 2.3.2 Data Aggregation Flow
- [ ] Create scheduled trigger (every 5 minutes)
- [ ] Read recent data from TimescaleDB
- [ ] Calculate aggregates (avg, min, max)
- [ ] Store in continuous aggregates
- [ ] Send alerts if anomaly detected

#### 2.3.3 ERP Integration Flow (Optional)
- [ ] Create HTTP listener for ERP events
- [ ] Parse ERP data
- [ ] Store to MySQL
- [ ] Trigger AI analysis if needed

**Files to create:**
- `node-red/flows.json` - Complete flow definitions

---

### 2.4 Grafana Dashboards (Priority: MEDIUM)

#### 2.4.1 IoT Dashboard
**Panels:**
- [ ] Real-time sensor values (Stat panels)
- [ ] Temperature time-series (Graph)
- [ ] Humidity time-series (Graph)
- [ ] Pressure time-series (Graph)
- [ ] Sensor status table
- [ ] Device status map
- [ ] Alert history

**Queries:**
```sql
-- Latest sensor values
SELECT sensor_id, value, unit, timestamp
FROM sensor_data
WHERE timestamp > NOW() - INTERVAL '1 hour'
ORDER BY timestamp DESC;

-- Hourly averages
SELECT bucket, avg_value, min_value, max_value
FROM sensor_data_hourly
WHERE bucket > NOW() - INTERVAL '24 hours'
ORDER BY bucket DESC;
```

#### 2.4.2 ERP Dashboard
**Panels:**
- [ ] Total orders (Stat)
- [ ] Total revenue (Stat)
- [ ] Inventory value (Stat)
- [ ] Production efficiency (Gauge)
- [ ] Orders by status (Pie chart)
- [ ] Daily revenue trend (Graph)
- [ ] Top products (Bar chart)
- [ ] Recent orders table

**Queries:**
```sql
-- KPIs
SELECT 
  COUNT(*) as total_orders,
  SUM(total_amount) as total_revenue
FROM orders
WHERE order_date > DATE_SUB(NOW(), INTERVAL 30 DAY);

-- Daily revenue
SELECT 
  DATE(order_date) as day,
  SUM(total_amount) as revenue
FROM orders
WHERE status = 'completed'
GROUP BY DATE(order_date)
ORDER BY day DESC
LIMIT 30;
```

#### 2.4.3 AI Insights Dashboard
**Panels:**
- [ ] Latest AI insights (Table)
- [ ] AI-generated summary (Text panel)
- [ ] Recommendations (Alert list)
- [ ] Correlation analysis (Graph)
- [ ] Anomaly detection (Heatmap)

**Data Source:**
- Mix of API calls to backend and database queries

**Files to create:**
- `grafana/dashboards/iot_dashboard.json`
- `grafana/dashboards/erp_dashboard.json`
- `grafana/dashboards/ai_insights_dashboard.json`

---

### 2.5 Testing & Validation (Priority: HIGH)

#### 2.5.1 Unit Tests
- [ ] Test database services
- [ ] Test MQTT service
- [ ] Test Gemini service
- [ ] Test data processor
- [ ] Test API endpoints

**Files to create:**
- `backend/tests/test_services.py`
- `backend/tests/test_mqtt.py`
- `backend/tests/test_ai.py`

#### 2.5.2 Integration Tests
- [ ] Test MQTT → Database flow
- [ ] Test API → Database queries
- [ ] Test AI with real data
- [ ] Test Node-RED flows

**Files to create:**
- `backend/tests/test_integration.py`

#### 2.5.3 End-to-End Tests
- [ ] Publish MQTT message → Verify in database
- [ ] Query API → Verify response
- [ ] Trigger AI analysis → Verify insights
- [ ] Check Grafana dashboards

**Test Script:**
```bash
# Publish test sensor data
python tests/e2e/test_sensor_data.py

# Verify in TimescaleDB
docker exec -it erp_timescaledb psql -U postgres -d iot_data \
  -c "SELECT * FROM sensor_data ORDER BY timestamp DESC LIMIT 5;"

# Test API
curl http://localhost:8000/api/iot/sensors/sensor_001/latest

# Test AI
curl -X POST http://localhost:8000/api/ai/summary
```

---

### 2.6 Sample Data & Demo (Priority: LOW)

#### 2.6.1 Create Sample Data Generator
- [ ] Create Python script to generate IoT data
- [ ] Create script to generate ERP transactions
- [ ] Publish to MQTT broker continuously
- [ ] Insert ERP data to MySQL

**Files to create:**
- `scripts/generate_iot_data.py`
- `scripts/generate_erp_data.py`
- `scripts/demo_runner.py`

#### 2.6.2 Demo Scenarios
- [ ] Normal operation scenario
- [ ] High temperature alert scenario
- [ ] Inventory low stock scenario
- [ ] Production efficiency drop scenario

---

## 📦 Deliverables

### Code
- [ ] Fully functional backend API
- [ ] MQTT integration working
- [ ] AI integration working
- [ ] Node-RED flows configured
- [ ] Unit and integration tests

### Documentation
- [ ] API documentation updated
- [ ] Setup guide updated
- [ ] Architecture diagram updated
- [ ] User guide created

### Dashboards
- [ ] IoT monitoring dashboard
- [ ] ERP KPI dashboard
- [ ] AI insights dashboard

### Demo
- [ ] Sample data generators
- [ ] Demo script
- [ ] Video walkthrough

---

## 🗓️ Timeline Estimate

| Task | Duration | Dependencies |
|------|----------|--------------|
| 2.1 Backend Core | 3-5 days | None |
| 2.2 AI Integration | 2-3 days | 2.1 |
| 2.3 Node-RED Flows | 2-3 days | 2.1 |
| 2.4 Grafana Dashboards | 2-3 days | 2.1, 2.3 |
| 2.5 Testing | 2-3 days | 2.1, 2.2, 2.3 |
| 2.6 Demo & Documentation | 1-2 days | All above |

**Total Estimated Time: 12-19 days**

---

## 🚀 Getting Started with Phase 2

### Step 1: Setup Environment
```bash
# Copy env file and add Gemini API key
cp backend/env.example backend/.env
nano backend/.env  # Add your GEMINI_API_KEY
```

### Step 2: Start Services
```bash
cd docker
docker-compose up -d
```

### Step 3: Install Dependencies
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 4: Run Tests
```bash
cd backend
pytest tests/ -v
```

### Step 5: Start Backend
```bash
python -m app.main
```

### Step 6: Verify
- Backend API: http://localhost:8000/api/docs
- Grafana: http://localhost:3000
- Node-RED: http://localhost:1880

---

## 📌 Next Steps

1. **Start with 2.1.1** - Database connections (most critical)
2. **Then 2.1.2** - MQTT integration
3. **Then 2.2.1** - Gemini setup
4. **Then 2.1.3** - API implementation
5. **Continue sequentially** through other tasks

---

## 🔗 Related Documents

- [SETUP.md](SETUP.md) - Setup instructions
- [API.md](API.md) - API documentation
- [ARCHITECTURE.md](ARCHITECTURE.md) - System architecture
- [CHANGES.md](../CHANGES.md) - Recent changes

---

## ❓ Questions or Issues?

If you encounter issues during Phase 2 implementation:
1. Check logs: `docker-compose logs -f`
2. Verify connections: Run health checks
3. Review documentation
4. Check database data: Use SQL queries to verify
