"""
IoT API Endpoints
Endpoints untuk data IoT dari MQTT/TimescaleDB
"""

from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from datetime import datetime

router = APIRouter()


@router.get("/sensors")
async def get_sensors():
    """Get list of all IoT sensors"""
    from app.services.timescale_service import timescale_service
    
    try:
        query = "SELECT * FROM sensors ORDER BY sensor_id"
        sensors = timescale_service.execute_query(query)
        
        # Convert datetime to string for JSON serialization
        for sensor in sensors:
            if 'created_at' in sensor and sensor['created_at']:
                sensor['created_at'] = sensor['created_at'].isoformat()
            if 'updated_at' in sensor and sensor['updated_at']:
                sensor['updated_at'] = sensor['updated_at'].isoformat()
        
        return {
            "sensors": sensors,
            "count": len(sensors)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching sensors: {str(e)}")


@router.get("/sensors/{sensor_id}/data")
async def get_sensor_data(
    sensor_id: str,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None,
    limit: int = Query(100, ge=1, le=1000)
):
    """Get time-series data from specific sensor"""
    from app.services.timescale_service import timescale_service
    
    try:
        data = timescale_service.get_sensor_data(
            sensor_id=sensor_id,
            start_time=start_time,
            end_time=end_time,
            limit=limit
        )
        
        # Convert datetime to string
        for item in data:
            if 'timestamp' in item and item['timestamp']:
                item['timestamp'] = item['timestamp'].isoformat()
        
        return {
            "sensor_id": sensor_id,
            "data": data,
            "count": len(data),
            "start_time": start_time.isoformat() if start_time else None,
            "end_time": end_time.isoformat() if end_time else None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching sensor data: {str(e)}")


@router.get("/sensors/{sensor_id}/latest")
async def get_sensor_latest(sensor_id: str):
    """Get latest reading from sensor"""
    from app.services.timescale_service import timescale_service
    
    try:
        data = timescale_service.get_sensor_data(sensor_id=sensor_id, limit=1)
        
        if not data:
            raise HTTPException(status_code=404, detail="No data found for sensor")
        
        latest = data[0]
        if 'timestamp' in latest and latest['timestamp']:
            latest['timestamp'] = latest['timestamp'].isoformat()
        
        return {
            "sensor_id": sensor_id,
            "latest": latest
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching latest data: {str(e)}")


@router.get("/devices")
async def get_devices():
    """Get list of all IoT devices"""
    # For now, return mock data
    # TODO: Add devices table to TimescaleDB
    return {
        "devices": [
            {"id": "device_001", "type": "gateway", "status": "online", "last_seen": datetime.now().isoformat()},
            {"id": "device_002", "type": "plc", "status": "online", "last_seen": datetime.now().isoformat()},
        ],
        "count": 2
    }


@router.post("/publish")
async def publish_mqtt_message(topic: str, payload: dict):
    """Publish message to MQTT broker"""
    from app.services.mqtt_service import mqtt_service
    
    try:
        if not mqtt_service.is_connected:
            raise HTTPException(status_code=503, detail="MQTT broker not connected")
        
        success = mqtt_service.publish(topic, payload)
        
        if success:
            return {
                "status": "published",
                "topic": topic,
                "payload": payload
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to publish message")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error publishing message: {str(e)}")


@router.get("/stats")
async def get_iot_stats():
    """Get IoT processing statistics"""
    from app.services.iot_processor import iot_processor
    
    return {
        "processor_stats": iot_processor.get_stats(),
        "mqtt_status": "connected" if mqtt_service.is_connected else "disconnected"
    }
