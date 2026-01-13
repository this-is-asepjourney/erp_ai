"""
FastAPI Main Application
Entry point untuk ERP AI Backend
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.core.config import settings
from app.api import iot, erp, ai, auth
from app.services.mqtt_service import mqtt_service
from app.services.timescale_service import timescale_service
from app.services.mysql_service import mysql_service
from app.services.gemini_service import gemini_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    # Startup
    print("🚀 Starting ERP AI Backend...")
    
    # Connect to databases
    print("📊 Connecting to TimescaleDB...")
    timescale_service.connect()
    
    print("📊 Connecting to MySQL...")
    mysql_service.connect()
    
    # Initialize Gemini AI
    print("🤖 Initializing Gemini AI...")
    gemini_service.initialize()
    
    # Connect to MQTT
    print("📡 Connecting to MQTT broker...")
    mqtt_service.connect()
    
    print("✅ All services initialized successfully!")
    
    yield
    
    # Shutdown
    print("🛑 Shutting down ERP AI Backend...")
    
    mqtt_service.disconnect()
    timescale_service.disconnect()
    mysql_service.disconnect()
    
    print("✅ Shutdown complete!")


# Initialize FastAPI app
app = FastAPI(
    title="ERP AI API",
    description="Backend API untuk sistem ERP terintegrasi dengan IoT dan AI",
    version="0.1.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(iot.router, prefix="/api/iot", tags=["IoT"])
app.include_router(erp.router, prefix="/api/erp", tags=["ERP"])
app.include_router(ai.router, prefix="/api/ai", tags=["AI"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "ERP AI Backend API",
        "version": "0.1.0",
        "docs": "/api/docs",
        "status": "operational"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "services": {
            "api": "running",
            "mqtt": "connected" if mqtt_service.is_connected else "disconnected",
            "timescaledb": "connected" if timescale_service.conn else "disconnected",
            "mysql": "connected" if mysql_service.conn else "disconnected",
            "gemini": "initialized" if gemini_service.model else "not_initialized"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
