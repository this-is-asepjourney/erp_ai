"""
TimescaleDB Service
Service untuk query data IoT dari TimescaleDB
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from app.core.config import settings
from typing import List, Optional, Dict, Any
from datetime import datetime


class TimescaleService:
    """Service untuk TimescaleDB operations"""
    
    def __init__(self):
        self.conn = None
    
    def connect(self):
        """Connect to TimescaleDB"""
        try:
            self.conn = psycopg2.connect(
                host=settings.TIMESCALE_HOST,
                port=settings.TIMESCALE_PORT,
                database=settings.TIMESCALE_DB,
                user=settings.TIMESCALE_USER,
                password=settings.TIMESCALE_PASSWORD
            )
            self.conn.autocommit = False
            print("✅ Connected to TimescaleDB")
            return True
        except Exception as e:
            print(f"❌ Failed to connect to TimescaleDB: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from TimescaleDB"""
        if self.conn:
            self.conn.close()
            print("✅ Disconnected from TimescaleDB")
    
    def get_sensor_data(
        self,
        sensor_id: str,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Get sensor data within time range"""
        if not self.conn:
            raise Exception("Not connected to TimescaleDB")
        
        query = """
            SELECT sensor_id, timestamp, value, unit, location, metadata
            FROM sensor_data
            WHERE sensor_id = %s
        """
        params = [sensor_id]
        
        if start_time:
            query += " AND timestamp >= %s"
            params.append(start_time)
        
        if end_time:
            query += " AND timestamp <= %s"
            params.append(end_time)
        
        query += " ORDER BY timestamp DESC LIMIT %s"
        params.append(limit)
        
        try:
            with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params)
                return [dict(row) for row in cur.fetchall()]
        except Exception as e:
            print(f"❌ Error querying sensor data: {e}")
            return []
    
    def insert_sensor_data(
        self, 
        sensor_id: str, 
        timestamp: datetime, 
        value: float, 
        unit: str,
        location: str = None,
        metadata: dict = None
    ) -> bool:
        """Insert sensor data"""
        if not self.conn:
            raise Exception("Not connected to TimescaleDB")
        
        query = """
            INSERT INTO sensor_data (sensor_id, timestamp, value, unit, location, metadata)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        
        try:
            with self.conn.cursor() as cur:
                cur.execute(query, (sensor_id, timestamp, value, unit, location, metadata))
                self.conn.commit()
                return True
        except Exception as e:
            self.conn.rollback()
            print(f"❌ Error inserting sensor data: {e}")
            return False
    
    def execute_query(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        """Execute custom query"""
        if not self.conn:
            raise Exception("Not connected to TimescaleDB")
        
        try:
            with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params)
                return [dict(row) for row in cur.fetchall()]
        except Exception as e:
            print(f"❌ Error executing query: {e}")
            return []
    
    def get_aggregated_data(
        self,
        sensor_id: str,
        bucket_interval: str = '1 hour',
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None
    ) -> List[Dict[str, Any]]:
        """Get aggregated sensor data"""
        if not self.conn:
            raise Exception("Not connected to TimescaleDB")
        
        query = f"""
            SELECT 
                time_bucket(%s, timestamp) AS bucket,
                AVG(value) as avg_value,
                MIN(value) as min_value,
                MAX(value) as max_value,
                COUNT(*) as count
            FROM sensor_data
            WHERE sensor_id = %s
        """
        params = [bucket_interval, sensor_id]
        
        if start_time:
            query += " AND timestamp >= %s"
            params.append(start_time)
        
        if end_time:
            query += " AND timestamp <= %s"
            params.append(end_time)
        
        query += " GROUP BY bucket ORDER BY bucket DESC LIMIT 100"
        
        try:
            with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params)
                return [dict(row) for row in cur.fetchall()]
        except Exception as e:
            print(f"❌ Error querying aggregated data: {e}")
            return []


# Singleton instance
timescale_service = TimescaleService()
