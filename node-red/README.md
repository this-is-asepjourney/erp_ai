# Node-RED Configuration

Node-RED digunakan untuk processing data IoT dari MQTT ke TimescaleDB.

## Flow yang akan dibuat (Phase 2):

1. **MQTT Input Flow**
   - Subscribe ke topic MQTT dari EMQX
   - Parse data sensor
   - Validasi data

2. **Data Processing Flow**
   - Filter data yang tidak valid
   - Transform data format
   - Aggregation (jika diperlukan)

3. **Database Output Flow**
   - Insert ke TimescaleDB
   - Handle errors
   - Logging

## Access Node-RED

- URL: http://localhost:1880
- Username: (belum dikonfigurasi)
- Password: (belum dikonfigurasi)

## Install Additional Nodes

Nodes yang mungkin diperlukan:
```bash
cd /data
npm install node-red-contrib-postgresql
npm install node-red-contrib-timescaledb
```
