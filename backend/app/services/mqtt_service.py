"""
MQTT Service
Service untuk koneksi dan handling MQTT messages
"""

import paho.mqtt.client as mqtt
from app.core.config import settings
import json


class MQTTService:
    """MQTT service untuk subscribe dan publish messages"""
    
    def __init__(self):
        self.client = mqtt.Client()
        # Set username/password only if provided (not empty)
        if settings.MQTT_USERNAME and settings.MQTT_PASSWORD:
            self.client.username_pw_set(settings.MQTT_USERNAME, settings.MQTT_PASSWORD)
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.is_connected = False
    
    def on_connect(self, client, userdata, flags, rc):
        """Callback ketika connected ke MQTT broker"""
        if rc == 0:
            print(f"Connected to MQTT Broker: {settings.MQTT_BROKER}")
            self.is_connected = True
            # Subscribe to topics
            for topic in settings.MQTT_TOPICS:
                client.subscribe(topic)
                print(f"Subscribed to topic: {topic}")
        else:
            print(f"Failed to connect, return code {rc}")
    
    def on_message(self, client, userdata, msg):
        """Callback ketika menerima message"""
        try:
            payload = json.loads(msg.payload.decode())
            print(f"📨 Received message on {msg.topic}")
            
            # Process message based on topic
            from app.services.iot_processor import iot_processor
            
            if msg.topic.startswith('iot/sensors/'):
                iot_processor.process_sensor_message(msg.topic, payload)
            elif msg.topic.startswith('iot/devices/'):
                iot_processor.process_device_message(msg.topic, payload)
            else:
                print(f"⚠️ Unknown topic pattern: {msg.topic}")
                
        except json.JSONDecodeError as e:
            print(f"❌ Invalid JSON payload: {e}")
        except Exception as e:
            print(f"❌ Error processing message: {e}")
    
    def connect(self):
        """Connect to MQTT broker"""
        try:
            self.client.connect(settings.MQTT_BROKER, settings.MQTT_PORT, 60)
            self.client.loop_start()
            return True
        except Exception as e:
            print(f"Failed to connect to MQTT broker: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from MQTT broker"""
        self.client.loop_stop()
        self.client.disconnect()
        self.is_connected = False
    
    def publish(self, topic: str, payload: dict):
        """Publish message to topic"""
        if not self.is_connected:
            raise Exception("Not connected to MQTT broker")
        
        message = json.dumps(payload)
        result = self.client.publish(topic, message)
        return result.is_published()


# Singleton instance
mqtt_service = MQTTService()
