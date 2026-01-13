#!/usr/bin/env python3
"""
IoT Data Generator
Generate sample IoT sensor data and publish to MQTT
"""

import paho.mqtt.client as mqtt
import json
import time
import random
from datetime import datetime, timedelta
import sys


class IoTDataGenerator:
    """Generate and publish IoT sensor data"""
    
    def __init__(self, broker='localhost', port=1883):
        self.client = mqtt.Client()
        self.broker = broker
        self.port = port
        self.running = False
        
        # Sensor configurations
        self.sensors = {
            'sensor_001': {
                'type': 'temperature',
                'location': 'warehouse_1',
                'unit': '°C',
                'base_value': 25.0,
                'variance': 3.0,
                'min': 20.0,
                'max': 35.0
            },
            'sensor_002': {
                'type': 'humidity',
                'location': 'warehouse_1',
                'unit': '%',
                'base_value': 60.0,
                'variance': 10.0,
                'min': 40.0,
                'max': 80.0
            },
            'sensor_003': {
                'type': 'pressure',
                'location': 'production_1',
                'unit': 'bar',
                'base_value': 1.0,
                'variance': 0.1,
                'min': 0.8,
                'max': 1.2
            }
        }
    
    def connect(self):
        """Connect to MQTT broker"""
        try:
            self.client.connect(self.broker, self.port, 60)
            print(f"✅ Connected to MQTT broker at {self.broker}:{self.port}")
            return True
        except Exception as e:
            print(f"❌ Failed to connect to MQTT broker: {e}")
            return False
    
    def generate_sensor_value(self, sensor_config):
        """Generate realistic sensor value"""
        base = sensor_config['base_value']
        variance = sensor_config['variance']
        
        # Add random variance
        value = base + random.uniform(-variance, variance)
        
        # Add slight trend (simulate environmental changes)
        trend = random.choice([-0.1, 0, 0.1])
        value += trend
        
        # Clamp to min/max
        value = max(sensor_config['min'], min(sensor_config['max'], value))
        
        return round(value, 2)
    
    def publish_sensor_data(self, sensor_id):
        """Publish data for a single sensor"""
        config = self.sensors[sensor_id]
        
        payload = {
            'sensor_id': sensor_id,
            'value': self.generate_sensor_value(config),
            'unit': config['unit'],
            'location': config['location'],
            'timestamp': datetime.now().isoformat()
        }
        
        topic = f"iot/sensors/{sensor_id}"
        
        try:
            self.client.publish(topic, json.dumps(payload))
            print(f"📤 {sensor_id}: {payload['value']}{payload['unit']} @ {payload['location']}")
            return True
        except Exception as e:
            print(f"❌ Error publishing {sensor_id}: {e}")
            return False
    
    def run(self, interval=5, duration=None):
        """Run continuous data generation"""
        if not self.connect():
            return
        
        self.running = True
        start_time = time.time()
        
        print(f"\n🚀 Starting IoT data generation (interval: {interval}s)")
        if duration:
            print(f"   Duration: {duration}s")
        print("   Press Ctrl+C to stop\n")
        
        try:
            count = 0
            while self.running:
                # Publish data for all sensors
                for sensor_id in self.sensors:
                    self.publish_sensor_data(sensor_id)
                
                count += 1
                print(f"   Batch {count} completed\n")
                
                # Check duration
                if duration and (time.time() - start_time) >= duration:
                    print(f"✅ Duration {duration}s reached, stopping...")
                    break
                
                # Wait for next interval
                time.sleep(interval)
                
        except KeyboardInterrupt:
            print("\n⏹️  Stopped by user")
        finally:
            self.client.disconnect()
            print("✅ Disconnected from MQTT broker")
    
    def publish_batch(self, count=10, delay=1):
        """Publish a batch of data"""
        if not self.connect():
            return
        
        print(f"\n📤 Publishing {count} batches with {delay}s delay...")
        
        try:
            for i in range(count):
                for sensor_id in self.sensors:
                    self.publish_sensor_data(sensor_id)
                print(f"   Batch {i+1}/{count} completed")
                if i < count - 1:
                    time.sleep(delay)
        finally:
            self.client.disconnect()
            print("✅ Batch publishing complete")


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Generate IoT sensor data')
    parser.add_argument('--broker', default='localhost', help='MQTT broker host')
    parser.add_argument('--port', type=int, default=1883, help='MQTT broker port')
    parser.add_argument('--interval', type=int, default=5, help='Publish interval in seconds')
    parser.add_argument('--duration', type=int, help='Run duration in seconds (default: infinite)')
    parser.add_argument('--batch', type=int, help='Publish N batches and exit')
    parser.add_argument('--delay', type=int, default=1, help='Delay between batches (for --batch mode)')
    
    args = parser.parse_args()
    
    generator = IoTDataGenerator(broker=args.broker, port=args.port)
    
    if args.batch:
        generator.publish_batch(count=args.batch, delay=args.delay)
    else:
        generator.run(interval=args.interval, duration=args.duration)


if __name__ == '__main__':
    main()
