"""
AI API Endpoints
Endpoints untuk Gemini AI analysis dan insights
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

router = APIRouter()


class ChatRequest(BaseModel):
    """Chat request model"""
    message: str
    context: Optional[dict] = None


class AnalysisRequest(BaseModel):
    """Analysis request model"""
    data_type: str  # "iot", "erp", "combined"
    time_range: Optional[str] = "24h"
    metrics: Optional[List[str]] = None


@router.post("/chat")
async def chat_with_ai(request: ChatRequest):
    """Chat dengan AI tentang data ERP/IoT"""
    from app.services.gemini_service import gemini_service
    from app.services.context_builder import context_builder
    
    try:
        # Build context summary if provided
        context_summary = None
        if request.context:
            context_summary = context_builder.summarize_for_prompt(request.context)
        
        response = gemini_service.chat_with_context(
            message=request.message,
            context=context_summary or request.context
        )
        
        return {
            "response": response,
            "context": request.context,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error in AI chat: {str(e)}")


@router.post("/analyze")
async def analyze_data(request: AnalysisRequest):
    """Analisis data dengan AI"""
    from app.services.gemini_service import gemini_service
    from app.services.timescale_service import timescale_service
    from app.services.mysql_service import mysql_service
    from app.services.context_builder import context_builder
    from app.utils.helpers import parse_time_range
    
    try:
        # Fetch data based on type
        data_to_analyze = {}
        
        if request.data_type in ['iot', 'combined']:
            # Fetch IoT data
            start_time, end_time = parse_time_range(request.time_range)
            # For demo, use first sensor
            sensor_data = timescale_service.get_sensor_data(
                sensor_id='sensor_001',
                start_time=start_time,
                end_time=end_time,
                limit=100
            )
            data_to_analyze['iot'] = context_builder.build_iot_context(sensor_data)
        
        if request.data_type in ['erp', 'combined']:
            # Fetch ERP data
            orders = mysql_service.get_orders(limit=50)
            inventory = mysql_service.get_inventory()
            kpi = mysql_service.get_kpi()
            data_to_analyze['erp'] = context_builder.build_erp_context(
                orders=orders,
                inventory=inventory,
                kpi=kpi
            )
        
        # Analyze with Gemini
        analysis = gemini_service.analyze_data(data_to_analyze, request.data_type)
        
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing data: {str(e)}")


@router.get("/insights")
async def get_insights():
    """Get latest AI insights"""
    # For now, return mock insights
    # TODO: Store and retrieve historical insights
    return {
        "insights": [
            {
                "type": "iot",
                "title": "Normal Operations",
                "description": "All IoT sensors operating within normal parameters",
                "severity": "info",
                "timestamp": datetime.now().isoformat()
            }
        ],
        "generated_at": datetime.now().isoformat()
    }


@router.get("/summary")
async def get_summary(time_range: str = "24h"):
    """Get AI-generated summary"""
    from app.services.gemini_service import gemini_service
    from app.services.timescale_service import timescale_service
    from app.services.mysql_service import mysql_service
    from app.services.context_builder import context_builder
    from app.utils.helpers import parse_time_range
    
    try:
        # Fetch IoT data
        start_time, end_time = parse_time_range(time_range)
        sensor_data = timescale_service.get_sensor_data(
            sensor_id='sensor_001',
            start_time=start_time,
            end_time=end_time,
            limit=100
        )
        iot_context = context_builder.build_iot_context(sensor_data)
        
        # Fetch ERP data
        orders = mysql_service.get_orders(limit=50)
        inventory = mysql_service.get_inventory()
        kpi = mysql_service.get_kpi()
        erp_context = context_builder.build_erp_context(
            orders=orders,
            inventory=inventory,
            kpi=kpi
        )
        
        # Generate summary
        summary = gemini_service.generate_summary(iot_context, erp_context)
        
        return {
            "time_range": time_range,
            "summary": summary,
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating summary: {str(e)}")
