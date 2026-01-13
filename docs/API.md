# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
(Will be implemented in Phase 2)

## Endpoints

### General

#### Health Check
```http
GET /health
```

Response:
```json
{
  "status": "healthy",
  "services": {
    "api": "running",
    "mqtt": "connected",
    "timescaledb": "connected",
    "postgresql": "connected",
    "gemini": "initialized"
  }
}
```

---

### IoT Endpoints

#### Get All Sensors
```http
GET /api/iot/sensors
```

Response:
```json
{
  "sensors": [
    {
      "id": "sensor_001",
      "type": "temperature",
      "location": "warehouse_1",
      "status": "active"
    }
  ]
}
```

#### Get Sensor Data
```http
GET /api/iot/sensors/{sensor_id}/data?start_time=2026-01-01T00:00:00Z&end_time=2026-01-13T23:59:59Z&limit=100
```

Parameters:
- `sensor_id`: Sensor ID (required)
- `start_time`: Start timestamp (optional)
- `end_time`: End timestamp (optional)
- `limit`: Max records (default: 100, max: 1000)

Response:
```json
{
  "sensor_id": "sensor_001",
  "data": [
    {
      "timestamp": "2026-01-13T10:00:00Z",
      "value": 25.5,
      "unit": "°C"
    }
  ],
  "count": 1
}
```

#### Get All Devices
```http
GET /api/iot/devices
```

#### Publish MQTT Message
```http
POST /api/iot/publish
```

Body:
```json
{
  "topic": "iot/sensors/temp1",
  "payload": {
    "value": 25.5,
    "unit": "°C"
  }
}
```

---

### ERP Endpoints

#### Get Orders
```http
GET /api/erp/orders?status=pending&limit=100
```

Parameters:
- `status`: Filter by status (optional)
- `limit`: Max records (default: 100)

Response:
```json
{
  "orders": [
    {
      "order_id": "ORD001",
      "customer_id": "CUST001",
      "order_date": "2026-01-10T10:00:00Z",
      "status": "pending",
      "total_amount": 1000000,
      "currency": "IDR"
    }
  ],
  "count": 1
}
```

#### Get Order Detail
```http
GET /api/erp/orders/{order_id}
```

#### Get Inventory
```http
GET /api/erp/inventory?location=warehouse_1
```

#### Get Production Data
```http
GET /api/erp/production?limit=100
```

#### Get KPIs
```http
GET /api/erp/kpi
```

Response:
```json
{
  "total_orders": 150,
  "total_revenue": 50000000,
  "inventory_value": 10000000,
  "production_efficiency": 87.5
}
```

---

### AI Endpoints

#### Chat with AI
```http
POST /api/ai/chat
```

Body:
```json
{
  "message": "Bagaimana performa produksi hari ini?",
  "context": {
    "time_range": "24h",
    "include_iot": true,
    "include_erp": true
  }
}
```

Response:
```json
{
  "response": "Berdasarkan data 24 jam terakhir...",
  "context": {...}
}
```

#### Analyze Data
```http
POST /api/ai/analyze
```

Body:
```json
{
  "data_type": "combined",
  "time_range": "24h",
  "metrics": ["temperature", "production", "efficiency"]
}
```

Response:
```json
{
  "data_type": "combined",
  "insights": [
    "Temperature di warehouse 1 stabil",
    "Produksi meningkat 5%"
  ],
  "summary": "Operasi berjalan normal dengan peningkatan efisiensi",
  "recommendations": [
    "Maintain current temperature settings"
  ]
}
```

#### Get Latest Insights
```http
GET /api/ai/insights
```

#### Get AI Summary
```http
GET /api/ai/summary?time_range=24h
```

Response:
```json
{
  "time_range": "24h",
  "iot_summary": "All IoT devices operating normally. Average temperature: 25°C",
  "erp_summary": "Sales increased by 5%. 15 orders completed.",
  "combined_insights": "Production efficiency correlates with stable temperature"
}
```

---

## Error Responses

All endpoints return errors in this format:

```json
{
  "detail": "Error message here"
}
```

Common HTTP status codes:
- `200`: Success
- `400`: Bad Request
- `404`: Not Found
- `500`: Internal Server Error

---

## Interactive Documentation

FastAPI provides interactive API documentation:

- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc
