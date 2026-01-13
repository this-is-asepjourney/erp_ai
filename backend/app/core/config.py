"""
Application Configuration
Settings untuk semua service connections dan configurations
"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "ERP AI Backend"
    DEBUG: bool = True
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8080"]
    
    # MQTT/Mosquitto
    MQTT_BROKER: str = "localhost"
    MQTT_PORT: int = 1883
    MQTT_USERNAME: str = ""  # Empty for anonymous (change in production)
    MQTT_PASSWORD: str = ""  # Empty for anonymous (change in production)
    MQTT_TOPICS: List[str] = ["iot/sensors/#", "iot/devices/#"]
    
    # TimescaleDB (IoT Data)
    TIMESCALE_HOST: str = "localhost"
    TIMESCALE_PORT: int = 5433
    TIMESCALE_DB: str = "iot_data"
    TIMESCALE_USER: str = "postgres"
    TIMESCALE_PASSWORD: str = "password"
    
    # MySQL (ERP Data)
    MYSQL_HOST: str = "localhost"
    MYSQL_PORT: int = 3306
    MYSQL_DB: str = "erp_data"
    MYSQL_USER: str = "erp_user"
    MYSQL_PASSWORD: str = "password"
    
    # Gemini AI
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.0-flash-exp"
    
    # Node-RED
    NODERED_URL: str = "http://localhost:1880"
    
    # Grafana
    GRAFANA_URL: str = "http://localhost:3000"
    GRAFANA_API_KEY: str = ""
    
    # Security
    SECRET_KEY: str = "erp-ai-secret-key-change-this-in-production-2026"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
