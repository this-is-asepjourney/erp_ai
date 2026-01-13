# Mosquitto MQTT Broker Configuration

Mosquitto adalah MQTT broker lightweight dan populer untuk IoT messaging.

## Configuration

File `mosquitto.conf` berisi konfigurasi untuk:
- MQTT port: 1883
- WebSocket port: 9001
- Logging
- Security settings
- Persistence

## Access

- **MQTT**: `mqtt://localhost:1883`
- **WebSocket**: `ws://localhost:9001`

## Security (Production)

Untuk production, sebaiknya:

1. **Disable anonymous access**:
```conf
allow_anonymous false
password_file /mosquitto/config/passwd
```

2. **Create password file**:
```bash
docker exec -it erp_mosquitto mosquitto_passwd -c /mosquitto/config/passwd admin
```

3. **Enable TLS**:
```conf
listener 8883
protocol mqtt
cafile /mosquitto/config/ca.crt
certfile /mosquitto/config/server.crt
keyfile /mosquitto/config/server.key
```

## Testing

Test MQTT connection:
```bash
# Subscribe
docker exec -it erp_mosquitto mosquitto_sub -t "iot/sensors/#" -v

# Publish
docker exec -it erp_mosquitto mosquitto_pub -t "iot/sensors/temp1" -m '{"value":25.5,"unit":"C"}'
```

## Topics Structure

```
iot/
├── sensors/
│   ├── temp1
│   ├── temp2
│   ├── humidity1
│   └── pressure1
└── devices/
    ├── gateway1
    └── plc1
```

## Monitoring

View logs:
```bash
docker exec -it erp_mosquitto tail -f /mosquitto/log/mosquitto.log
```

Check connections:
```bash
docker exec -it erp_mosquitto mosquitto_sub -t '$SYS/#' -v
```
