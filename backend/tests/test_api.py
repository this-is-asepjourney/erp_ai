"""
API Tests
Comprehensive tests for API endpoints
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


class TestGeneralEndpoints:
    """Test general API endpoints"""
    
    def test_root(self):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert data["status"] == "operational"
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "services" in data


class TestIoTEndpoints:
    """Test IoT API endpoints"""
    
    def test_get_sensors(self):
        """Test get sensors endpoint"""
        response = client.get("/api/iot/sensors")
        assert response.status_code == 200
        data = response.json()
        assert "sensors" in data
        assert "count" in data
    
    def test_get_sensor_data(self):
        """Test get sensor data endpoint"""
        response = client.get("/api/iot/sensors/sensor_001/data")
        assert response.status_code == 200
        data = response.json()
        assert "sensor_id" in data
        assert "data" in data
        assert "count" in data
    
    def test_get_sensor_latest(self):
        """Test get latest sensor reading"""
        response = client.get("/api/iot/sensors/sensor_001/latest")
        # May be 404 if no data, or 200 if data exists
        assert response.status_code in [200, 404]
    
    def test_get_devices(self):
        """Test get devices endpoint"""
        response = client.get("/api/iot/devices")
        assert response.status_code == 200
        data = response.json()
        assert "devices" in data
        assert "count" in data
    
    def test_get_iot_stats(self):
        """Test get IoT statistics"""
        response = client.get("/api/iot/stats")
        assert response.status_code == 200
        data = response.json()
        assert "processor_stats" in data
        assert "mqtt_status" in data
    
    def test_publish_mqtt(self):
        """Test publish MQTT message"""
        response = client.post(
            "/api/iot/publish",
            params={
                "topic": "test/topic",
                "payload": {"test": "data"}
            }
        )
        # May be 503 if MQTT not connected
        assert response.status_code in [200, 503]


class TestERPEndpoints:
    """Test ERP API endpoints"""
    
    def test_get_orders(self):
        """Test get orders endpoint"""
        response = client.get("/api/erp/orders")
        assert response.status_code == 200
        data = response.json()
        assert "orders" in data
        assert "count" in data
    
    def test_get_orders_with_status(self):
        """Test get orders with status filter"""
        response = client.get("/api/erp/orders?status=completed")
        assert response.status_code == 200
        data = response.json()
        assert data["status_filter"] == "completed"
    
    def test_get_order_detail(self):
        """Test get order detail"""
        response = client.get("/api/erp/orders/ORD001")
        # May be 404 if order doesn't exist
        assert response.status_code in [200, 404]
    
    def test_get_inventory(self):
        """Test get inventory endpoint"""
        response = client.get("/api/erp/inventory")
        assert response.status_code == 200
        data = response.json()
        assert "inventory" in data
        assert "total_items" in data
    
    def test_get_production(self):
        """Test get production endpoint"""
        response = client.get("/api/erp/production")
        assert response.status_code == 200
        data = response.json()
        assert "production" in data
        assert "count" in data
    
    def test_get_kpi(self):
        """Test get KPI endpoint"""
        response = client.get("/api/erp/kpi")
        assert response.status_code == 200
        data = response.json()
        assert "total_orders" in data
        assert "total_revenue" in data
        assert "inventory_value" in data
        assert "production_efficiency" in data


class TestAIEndpoints:
    """Test AI API endpoints"""
    
    def test_chat_ai(self):
        """Test AI chat endpoint"""
        response = client.post(
            "/api/ai/chat",
            json={"message": "Hello AI"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "response" in data
    
    def test_chat_ai_with_context(self):
        """Test AI chat with context"""
        response = client.post(
            "/api/ai/chat",
            json={
                "message": "What is the status?",
                "context": {"test": "context"}
            }
        )
        assert response.status_code == 200
    
    def test_analyze_iot_data(self):
        """Test analyze IoT data"""
        response = client.post(
            "/api/ai/analyze",
            json={
                "data_type": "iot",
                "time_range": "24h"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert "analysis" in data or "error" in data
    
    def test_analyze_erp_data(self):
        """Test analyze ERP data"""
        response = client.post(
            "/api/ai/analyze",
            json={
                "data_type": "erp",
                "time_range": "24h"
            }
        )
        assert response.status_code == 200
    
    def test_get_insights(self):
        """Test get insights endpoint"""
        response = client.get("/api/ai/insights")
        assert response.status_code == 200
        data = response.json()
        assert "insights" in data
    
    def test_get_summary(self):
        """Test get AI summary"""
        response = client.get("/api/ai/summary?time_range=24h")
        assert response.status_code == 200
        data = response.json()
        assert "summary" in data or "error" in data
        assert "time_range" in data


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
