# Perubahan dari Konfigurasi Awal

## Database Changes

### ✅ MySQL menggantikan PostgreSQL (untuk ERP Data)
**Alasan:**
- Lebih familiar dan widely adopted
- Excellent performance untuk transactional workloads
- Mature ecosystem dengan tools yang lengkap
- Kompatibilitas tinggi dengan berbagai aplikasi

**Yang Diubah:**
- Docker: PostgreSQL container → MySQL container
- Backend: postgres_service.py → mysql_service.py
- Database: init scripts disesuaikan untuk MySQL syntax
- Grafana: Datasource PostgreSQL → MySQL

### ✅ TimescaleDB Tetap Digunakan (untuk IoT Data)
**Alasan:**
- Optimized untuk time-series data dari sensor IoT
- Auto-aggregation dan continuous aggregates
- Retention policies untuk manajemen data otomatis
- Query performance jauh lebih baik untuk time-range queries
- Built on PostgreSQL (compatible dengan banyak tools)

**Keuntungan Hybrid Approach:**
```
MySQL (ERP)           TimescaleDB (IoT)
├─ Orders            ├─ Sensor data
├─ Inventory         ├─ Device status
├─ Production        ├─ Time-series metrics
└─ Customers         └─ Aggregated data
```

## MQTT Broker Changes

### ✅ Mosquitto menggantikan EMQX
**Alasan:**
- Lightweight dan resource-efficient
- Open-source Eclipse project (industri standard)
- Battle-tested dan stable
- Mudah dikonfigurasi
- Cocok untuk development dan production

**Yang Diubah:**
- Docker: EMQX container → Mosquitto container
- Port: Dashboard 18083 dihapus (Mosquitto tidak punya GUI)
- Port: WebSocket 9001 ditambahkan
- Config: mosquitto.conf untuk konfigurasi broker
- Backend: Authentication optional (untuk development)

**Dashboard MQTT:**
- EMQX memiliki built-in dashboard
- Mosquitto tidak punya GUI, tapi bisa monitor via:
  - `$SYS/#` topics
  - External tools (MQTT Explorer, MQTT.fx)
  - Logs

## File Structure Changes

### New Files:
```
mqtt/
├── mosquitto.conf       # Mosquitto configuration
└── README.md           # MQTT documentation

database/
├── mysql/
│   └── init.sql        # MySQL initialization (NEW)
└── timescale/
    └── init.sql        # Unchanged

backend/app/services/
├── mysql_service.py    # MySQL operations (NEW)
├── timescale_service.py # Unchanged
└── postgres_service.py  # Deprecated (kept for reference)
```

### Modified Files:
- `docker/docker-compose.yml` - Services updated
- `backend/app/core/config.py` - MySQL config
- `backend/requirements.txt` - Added mysql-connector-python
- `grafana/provisioning/datasources/datasources.yml` - MySQL datasource
- All documentation files

## Migration Notes

Jika Anda sudah punya data di PostgreSQL dan ingin migrate ke MySQL:

1. **Export data dari PostgreSQL:**
```bash
pg_dump -U postgres erp_data > erp_backup.sql
```

2. **Convert SQL syntax** (PostgreSQL → MySQL):
- `SERIAL` → `AUTO_INCREMENT`
- `TIMESTAMP` → `DATETIME`
- `TEXT` → `TEXT` (sama)
- Syntax functions mungkin berbeda

3. **Import ke MySQL:**
```bash
mysql -u erp_user -p erp_data < erp_converted.sql
```

## Performance Considerations

### MySQL vs PostgreSQL (ERP Data)
- **Read-heavy workloads**: MySQL slightly faster
- **Write-heavy workloads**: Similar performance
- **Complex queries**: PostgreSQL historically better, MySQL 8.x improved significantly
- **Full-text search**: Both support well
- **JSON support**: Both support, PostgreSQL more mature

### TimescaleDB untuk IoT
- **Insert rate**: 100K+ rows/second
- **Compression**: 90%+ storage savings
- **Query speed**: 10-100x faster than regular PostgreSQL untuk time-series
- **Automatic maintenance**: Continuous aggregates, retention policies

## Next Steps

1. **Test the new setup:**
```bash
cd docker
docker-compose up -d
```

2. **Verify connections:**
```bash
# MySQL
docker exec -it erp_mysql mysql -u erp_user -ppassword -e "SHOW DATABASES;"

# TimescaleDB
docker exec -it erp_timescaledb psql -U postgres -d iot_data -c "\dt"

# Mosquitto
docker exec -it erp_mosquitto mosquitto_sub -t '$SYS/#' -C 5
```

3. **Continue to Phase 2:**
- Implement full backend functionality
- Create Node-RED flows
- Build Grafana dashboards
- Integrate Gemini AI

## Recommendations

✅ **Keep this hybrid approach**
- MySQL sangat baik untuk ERP transactional data
- TimescaleDB optimal untuk IoT time-series data

✅ **Security untuk Production**
- Enable Mosquitto authentication
- Use TLS/SSL untuk MQTT
- Setup MySQL users dengan least privilege
- Secure Grafana dengan proper authentication

✅ **Monitoring**
- Setup alerts di Grafana
- Monitor database performance
- Track MQTT message rates
- Log AI API usage
