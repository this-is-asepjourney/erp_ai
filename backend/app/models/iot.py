"""
IoT Data Models
Models untuk data IoT/sensor
"""

from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class SensorData(BaseModel):
    """Sensor data model"""
    sensor_id: str
    timestamp: datetime
    value: float
    unit: str
    location: Optional[str] = None


class SensorInfo(BaseModel):
    """Sensor information model"""
    sensor_id: str
    sensor_type: str
    location: str
    status: str
    last_reading: Optional[datetime] = None


class DeviceInfo(BaseModel):
    """Device information model"""
    device_id: str
    device_type: str
    status: str
    ip_address: Optional[str] = None
    last_seen: Optional[datetime] = None
