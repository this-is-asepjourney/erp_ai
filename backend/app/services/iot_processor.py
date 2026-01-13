"""
IoT Data Processor
Process incoming IoT messages from MQTT and store to TimescaleDB
"""

from datetime import datetime
from typing import Dict, Any
import json
from app.services.timescale_service import timescale_service


class IoTProcessor:
    """Process IoT sensor data"""
    
    def __init__(self):
        self.processed_count = 0
        self.error_count = 0
    
    def process_sensor_message(self, topic: str, payload: Dict[str, Any]) -> bool:
        """Process sensor data message"""
        try:
            # Extract sensor_id from topic (e.g., iot/sensors/temp1)
            parts = topic.split('/')
            if len(parts) >= 3:
                sensor_id = parts[2]
            else:
                sensor_id = payload.get('sensor_id', 'unknown')
            
            # Extract values
            value = payload.get('value')
            unit = payload.get('unit', '')
            location = payload.get('location', '')
            timestamp = payload.get('timestamp')
            
            # Validate required fields
            if value is None:
                print(f"❌ Missing 'value' in message from {topic}")
                self.error_count += 1
                return False
            
            # Parse timestamp or use current time
            if timestamp:
                try:
                    if isinstance(timestamp, str):
                        ts = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                    else:
                        ts = datetime.fromtimestamp(timestamp / 1000)  # Assume milliseconds
                except Exception as e:
                    print(f"⚠️ Invalid timestamp, using current time: {e}")
                    ts = datetime.now()
            else:
                ts = datetime.now()
            
            # Store to TimescaleDB
            success = timescale_service.insert_sensor_data(
                sensor_id=sensor_id,
                timestamp=ts,
                value=float(value),
                unit=unit
            )
            
            if success:
                self.processed_count += 1
                print(f"✅ Stored: {sensor_id} = {value} {unit} @ {ts}")
                return True
            else:
                self.error_count += 1
                print(f"❌ Failed to store data for {sensor_id}")
                return False
                
        except Exception as e:
            print(f"❌ Error processing message from {topic}: {e}")
            self.error_count += 1
            return False
    
    def process_device_message(self, topic: str, payload: Dict[str, Any]) -> bool:
        """Process device status message"""
        try:
            # Extract device_id from topic
            parts = topic.split('/')
            if len(parts) >= 3:
                device_id = parts[2]
            else:
                device_id = payload.get('device_id', 'unknown')
            
            status = payload.get('status', 'unknown')
            print(f"📱 Device update: {device_id} - {status}")
            
            # TODO: Store device status to TimescaleDB
            # For now, just log it
            return True
            
        except Exception as e:
            print(f"❌ Error processing device message: {e}")
            return False
    
    def get_stats(self) -> Dict[str, int]:
        """Get processing statistics"""
        return {
            "processed": self.processed_count,
            "errors": self.error_count,
            "success_rate": round(
                (self.processed_count / (self.processed_count + self.error_count) * 100)
                if (self.processed_count + self.error_count) > 0 else 0, 
                2
            )
        }


# Singleton instance
iot_processor = IoTProcessor()
