# Architecture Documentation

## System Overview

Sistem ERP AI mengintegrasikan data IoT real-time dengan data transactional ERP dan memberikan insights menggunakan AI (Google Gemini).

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         IoT Devices                              │
│  (Sensors, PLCs, Gateways)                                       │
└────────────────────────┬────────────────────────────────────────┘
                         │ MQTT Protocol
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                  MQTT Broker (Mosquitto)                         │
│  - Lightweight message routing                                   │
│  - QoS handling                                                  │
│  - Topic management                                              │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Node-RED                                    │
│  - Data transformation                                           │
│  - Filtering & validation                                        │
│  - Aggregation                                                   │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   TimescaleDB                                    │
│  - Time-series data storage                                      │
│  - Continuous aggregates                                         │
│  - Data retention policies                                       │
└─────────────────────────────────────────────────────────────────┘


┌─────────────────────────────────────────────────────────────────┐
│                     ERP System                                   │
│  (Orders, Inventory, Production)                                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                       MySQL                                      │
│  - Transactional data                                            │
│  - ACID compliance                                               │
│  - Relational data                                               │
└─────────────────────────────────────────────────────────────────┘


┌─────────────────────────────────────────────────────────────────┐
│                   FastAPI Backend                                │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  API Layer                                                 │  │
│  │  - IoT endpoints                                           │  │
│  │  - ERP endpoints                                           │  │
│  │  - AI endpoints                                            │  │
│  └───────────────────┬───────────────────────────────────────┘  │
│                      │                                            │
│  ┌───────────────────▼───────────────────────────────────────┐  │
│  │  Business Logic Layer                                      │  │
│  │  - Data processor                                          │  │
│  │  - MQTT service                                            │  │
│  │  - Database services                                       │  │
│  │  - Gemini service                                          │  │
│  └───────────────────┬───────────────────────────────────────┘  │
│                      │                                            │
│  ┌───────────────────▼───────────────────────────────────────┐  │
│  │  Data Access Layer                                         │  │
│  │  - TimescaleDB connection (IoT)                            │  │
│  │  - MySQL connection (ERP)                                  │  │
│  │  - MQTT connection                                         │  │
│  └────────────────────────────────────────────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                   Google Gemini API                              │
│  - Data analysis                                                 │
│  - Insight generation                                            │
│  - Natural language responses                                    │
└─────────────────────────────────────────────────────────────────┘


                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Grafana                                     │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  IoT Dashboard                                             │  │
│  │  - Real-time charts                                        │  │
│  │  - Sensor monitoring                                       │  │
│  │  - Alerts                                                  │  │
│  └────────────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  ERP Dashboard                                             │  │
│  │  - KPIs                                                    │  │
│  │  - Reports                                                 │  │
│  │  - Analytics                                               │  │
│  └────────────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  AI Insights Dashboard                                     │  │
│  │  - AI-generated summaries                                  │  │
│  │  - Recommendations                                         │  │
│  │  - Predictions                                             │  │
│  └────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

### IoT Data Flow
1. **Sensor** generates data
2. **MQTT** publishes to broker (EMQX)
3. **Node-RED** subscribes, processes, and validates
4. **TimescaleDB** stores time-series data
5. **FastAPI** queries data for analysis
6. **Gemini AI** analyzes for insights
7. **Grafana** displays in dashboard

### ERP Data Flow
1. **ERP operations** create transactions
2. **PostgreSQL** stores transactional data
3. **FastAPI** queries and aggregates data
4. **Gemini AI** analyzes for insights
5. **Grafana** displays KPIs and reports

### AI Analysis Flow
1. **FastAPI** fetches data from both databases
2. **Data Processor** pre-processes and combines data
3. **Gemini Service** sends to Gemini API
4. **Gemini API** analyzes and generates insights
5. **FastAPI** returns results to client/dashboard

## Technology Stack

### Infrastructure
- **Docker**: Containerization
- **Docker Compose**: Service orchestration

### Backend
- **FastAPI**: Python web framework
- **Uvicorn**: ASGI server
- **Pydantic**: Data validation

### Databases
- **TimescaleDB**: Time-series database for IoT data (PostgreSQL extension)
- **MySQL**: Relational database for ERP data

### IoT & Messaging
- **Mosquitto**: Lightweight MQTT broker
- **Node-RED**: Flow-based programming for IoT
- **Paho MQTT**: Python MQTT client

### AI/ML
- **Google Gemini**: Generative AI for insights
- **google-generativeai**: Python SDK

### Visualization
- **Grafana**: Dashboard and visualization

### Security
- **python-jose**: JWT tokens
- **passlib**: Password hashing

## Design Decisions

### Why TimescaleDB for IoT?
- Optimized for time-series data
- Continuous aggregates for performance
- Automatic data retention policies
- Compatible with PostgreSQL tools

### Why MySQL for ERP?
- ACID compliance for transactional data
- Most popular open-source database
- Excellent performance for transactional workloads
- Mature ecosystem with extensive tools
- Wide industry adoption

### Why Node-RED?
- Visual programming for IoT flows
- Easy integration with MQTT
- Built-in data transformation
- Low-code approach

### Why Mosquitto?
- Lightweight and efficient
- Open-source Eclipse project
- Battle-tested in production
- Low resource footprint
- Industry standard MQTT broker

### Why Gemini?
- State-of-the-art language model
- Multimodal capabilities
- Fast response time
- Cost-effective

### Why Grafana?
- Rich visualization options
- Multiple data source support
- Alerting capabilities
- Enterprise-ready

## Scalability Considerations

### Horizontal Scaling
- FastAPI instances can be load-balanced
- EMQX supports clustering
- Databases can be replicated

### Vertical Scaling
- TimescaleDB benefits from more RAM
- FastAPI can utilize more CPU cores

### Data Management
- TimescaleDB retention policies
- Database partitioning
- Archive old data

## Security Considerations

### Network Security
- Use TLS for MQTT
- HTTPS for APIs
- VPN for remote access

### Authentication & Authorization
- JWT tokens for API
- MQTT username/password
- Database role-based access

### Data Security
- Encrypt sensitive data
- Secure API keys in environment variables
- Regular security audits

## Monitoring & Logging

### Application Monitoring
- FastAPI logs
- EMQX metrics
- Node-RED flow status

### Database Monitoring
- TimescaleDB performance
- PostgreSQL slow queries
- Connection pools

### System Monitoring
- Docker container health
- Resource usage
- Disk space

## Future Enhancements

### Phase 3 (Planned)
- Machine Learning models for prediction
- Advanced anomaly detection
- Real-time alerting system
- Mobile app

### Phase 4 (Planned)
- Multi-tenant support
- Advanced analytics
- Custom dashboard builder
- Integration with more ERP systems
