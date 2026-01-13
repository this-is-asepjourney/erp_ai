"""
Data Processor Service
Service untuk pre-processing data sebelum dikirim ke AI
"""

from typing import Dict, List
from datetime import datetime, timedelta


class DataProcessor:
    """Data processor untuk cleaning dan formatting data"""
    
    @staticmethod
    def process_iot_data(raw_data: List[Dict]) -> Dict:
        """Process raw IoT data"""
        if not raw_data:
            return {"error": "No data to process"}
        
        # Calculate statistics
        values = [d.get('value', 0) for d in raw_data]
        
        return {
            "count": len(values),
            "min": min(values) if values else 0,
            "max": max(values) if values else 0,
            "avg": sum(values) / len(values) if values else 0,
            "latest": values[0] if values else 0,
            "timestamp": datetime.now().isoformat()
        }
    
    @staticmethod
    def process_erp_data(raw_data: List[Dict]) -> Dict:
        """Process raw ERP data"""
        if not raw_data:
            return {"error": "No data to process"}
        
        return {
            "count": len(raw_data),
            "processed_at": datetime.now().isoformat(),
            "data": raw_data
        }
    
    @staticmethod
    def combine_data(iot_data: Dict, erp_data: Dict) -> Dict:
        """Combine IoT and ERP data for AI analysis"""
        return {
            "iot": iot_data,
            "erp": erp_data,
            "combined_at": datetime.now().isoformat()
        }
    
    @staticmethod
    def detect_anomalies(data: List[float], threshold: float = 2.0) -> List[int]:
        """Detect anomalies using simple threshold"""
        if not data:
            return []
        
        mean = sum(data) / len(data)
        std = (sum((x - mean) ** 2 for x in data) / len(data)) ** 0.5
        
        anomalies = []
        for i, value in enumerate(data):
            if abs(value - mean) > threshold * std:
                anomalies.append(i)
        
        return anomalies


# Singleton instance
data_processor = DataProcessor()
