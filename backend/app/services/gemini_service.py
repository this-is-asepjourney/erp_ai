"""
Gemini AI Service
Service untuk integrasi dengan Google Gemini API
"""

import google.generativeai as genai
from app.core.config import settings
from typing import List, Dict, Optional
from datetime import datetime


class GeminiService:
    """Service untuk Gemini AI operations"""
    
    def __init__(self):
        self.model = None
        self.chat = None
    
    def initialize(self):
        """Initialize Gemini API"""
        if not settings.GEMINI_API_KEY:
            print("Warning: GEMINI_API_KEY not set")
            return False
        
        try:
            genai.configure(api_key=settings.GEMINI_API_KEY)
            self.model = genai.GenerativeModel(settings.GEMINI_MODEL)
            print(f"Gemini API initialized with model: {settings.GEMINI_MODEL}")
            return True
        except Exception as e:
            print(f"Failed to initialize Gemini API: {e}")
            return False
    
    def chat_with_context(self, message: str, context: Optional[Dict] = None) -> str:
        """Chat dengan AI dengan context data ERP/IoT"""
        if not self.model:
            return "Gemini API belum diinisialisasi. Silakan set GEMINI_API_KEY di .env"
        
        try:
            from app.services.prompt_templates import build_chat_prompt
            
            # Build prompt dengan context
            prompt = build_chat_prompt(message, context)
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"❌ Error generating response: {e}")
            return f"Error: {str(e)}"
    
    def analyze_data(self, data: Dict, data_type: str) -> Dict:
        """Analisis data dengan AI"""
        if not self.model:
            return {"error": "Gemini API belum diinisialisasi"}
        
        try:
            from app.services.prompt_templates import build_data_analysis_prompt
            
            prompt = build_data_analysis_prompt(data_type, data)
            response = self.model.generate_content(prompt)
            
            return {
                "data_type": data_type,
                "analysis": response.text,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            print(f"❌ Error analyzing data: {e}")
            return {"error": str(e)}
    
    def generate_summary(self, iot_data: Dict, erp_data: Dict) -> str:
        """Generate summary dari kombinasi data IoT dan ERP"""
        if not self.model:
            return "Gemini API belum diinisialisasi"
        
        try:
            from app.services.prompt_templates import build_summary_prompt
            
            prompt = build_summary_prompt(iot_data, erp_data)
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"❌ Error generating summary: {e}")
            return f"Error: {str(e)}"
    
    def _build_prompt(self, message: str, context: Optional[Dict] = None) -> str:
        """Build prompt with context"""
        if not context:
            return message
        
        prompt = f"""
        Context:
        {context}
        
        User Question: {message}
        
        Berikan jawaban yang akurat berdasarkan context data ERP dan IoT yang tersedia.
        """
        return prompt
    
    def _parse_analysis(self, text: str) -> Dict:
        """Parse analysis result"""
        # Simple parsing - bisa diperbaiki dengan regex atau NLP
        return {
            "summary": text,
            "insights": [],
            "anomalies": [],
            "recommendations": []
        }


# Singleton instance
gemini_service = GeminiService()
