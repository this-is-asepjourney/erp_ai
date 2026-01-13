"""
Service Tests
Test individual services
"""

import pytest
from datetime import datetime


class TestMQTTService:
    """Test MQTT service"""
    
    def test_mqtt_import(self):
        """Test MQTT service can be imported"""
        from app.services.mqtt_service import mqtt_service
        assert mqtt_service is not None
    
    def test_mqtt_client_exists(self):
        """Test MQTT client is initialized"""
        from app.services.mqtt_service import mqtt_service
        assert mqtt_service.client is not None


class TestTimescaleService:
    """Test TimescaleDB service"""
    
    def test_timescale_import(self):
        """Test TimescaleDB service can be imported"""
        from app.services.timescale_service import timescale_service
        assert timescale_service is not None
    
    def test_get_sensor_data_structure(self):
        """Test get_sensor_data returns correct structure"""
        from app.services.timescale_service import timescale_service
        
        # This will return empty list if not connected, which is ok for unit test
        data = timescale_service.get_sensor_data('test_sensor', limit=1)
        assert isinstance(data, list)


class TestMySQLService:
    """Test MySQL service"""
    
    def test_mysql_import(self):
        """Test MySQL service can be imported"""
        from app.services.mysql_service import mysql_service
        assert mysql_service is not None
    
    def test_get_orders_structure(self):
        """Test get_orders returns correct structure"""
        from app.services.mysql_service import mysql_service
        
        # This will return empty list if not connected
        orders = mysql_service.get_orders(limit=1)
        assert isinstance(orders, list)
    
    def test_get_kpi_structure(self):
        """Test get_kpi returns correct structure"""
        from app.services.mysql_service import mysql_service
        
        kpi = mysql_service.get_kpi()
        assert isinstance(kpi, dict)
        assert "total_orders" in kpi
        assert "total_revenue" in kpi


class TestGeminiService:
    """Test Gemini AI service"""
    
    def test_gemini_import(self):
        """Test Gemini service can be imported"""
        from app.services.gemini_service import gemini_service
        assert gemini_service is not None
    
    def test_gemini_initialization(self):
        """Test Gemini can be initialized"""
        from app.services.gemini_service import gemini_service
        # Initialize will fail if no API key, which is ok
        result = gemini_service.initialize()
        assert isinstance(result, bool)


class TestIoTProcessor:
    """Test IoT data processor"""
    
    def test_processor_import(self):
        """Test IoT processor can be imported"""
        from app.services.iot_processor import iot_processor
        assert iot_processor is not None
    
    def test_get_stats(self):
        """Test processor statistics"""
        from app.services.iot_processor import iot_processor
        stats = iot_processor.get_stats()
        assert isinstance(stats, dict)
        assert "processed" in stats
        assert "errors" in stats
        assert "success_rate" in stats


class TestContextBuilder:
    """Test context builder"""
    
    def test_context_builder_import(self):
        """Test context builder can be imported"""
        from app.services.context_builder import context_builder
        assert context_builder is not None
    
    def test_build_iot_context(self):
        """Test building IoT context"""
        from app.services.context_builder import context_builder
        
        sample_data = [
            {"sensor_id": "test", "value": 25.5, "timestamp": datetime.now()}
        ]
        context = context_builder.build_iot_context(sample_data)
        assert isinstance(context, dict)
    
    def test_build_erp_context(self):
        """Test building ERP context"""
        from app.services.context_builder import context_builder
        
        sample_kpi = {
            "total_orders": 100,
            "total_revenue": 1000000
        }
        context = context_builder.build_erp_context(kpi=sample_kpi)
        assert isinstance(context, dict)
        assert "kpi" in context


class TestPromptTemplates:
    """Test prompt templates"""
    
    def test_templates_import(self):
        """Test prompt templates can be imported"""
        from app.services import prompt_templates
        assert prompt_templates is not None
    
    def test_build_chat_prompt(self):
        """Test building chat prompt"""
        from app.services.prompt_templates import build_chat_prompt
        
        prompt = build_chat_prompt("Test message")
        assert isinstance(prompt, str)
        assert len(prompt) > 0
    
    def test_build_analysis_prompt(self):
        """Test building analysis prompt"""
        from app.services.prompt_templates import build_data_analysis_prompt
        
        prompt = build_data_analysis_prompt("iot", {"test": "data"})
        assert isinstance(prompt, str)
        assert "iot" in prompt.lower()


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
