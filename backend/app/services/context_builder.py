"""
Context Builder
Build context from IoT and ERP data for AI analysis
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta


class ContextBuilder:
    """Build context for AI prompts"""
    
    @staticmethod
    def build_iot_context(sensor_data: List[Dict], aggregated_data: List[Dict] = None) -> Dict[str, Any]:
        """Build IoT context from sensor data"""
        if not sensor_data:
            return {"status": "no_data", "message": "No IoT data available"}
        
        # Calculate statistics
        values = [d['value'] for d in sensor_data if 'value' in d]
        
        context = {
            "sensor_count": len(set(d.get('sensor_id') for d in sensor_data)),
            "data_points": len(sensor_data),
            "latest_reading": sensor_data[0] if sensor_data else None,
            "statistics": {
                "min": min(values) if values else 0,
                "max": max(values) if values else 0,
                "avg": sum(values) / len(values) if values else 0,
                "current": values[0] if values else 0
            }
        }
        
        if aggregated_data:
            context["aggregated"] = aggregated_data
        
        return context
    
    @staticmethod
    def build_erp_context(
        orders: List[Dict] = None,
        inventory: List[Dict] = None,
        production: List[Dict] = None,
        kpi: Dict = None
    ) -> Dict[str, Any]:
        """Build ERP context"""
        context = {}
        
        if orders:
            context["orders"] = {
                "total": len(orders),
                "by_status": ContextBuilder._group_by(orders, 'status'),
                "latest": orders[:5] if len(orders) > 5 else orders
            }
        
        if inventory:
            context["inventory"] = {
                "total_items": len(inventory),
                "by_location": ContextBuilder._group_by(inventory, 'location'),
                "low_stock": [
                    item for item in inventory 
                    if item.get('quantity', 0) < 50
                ]
            }
        
        if production:
            context["production"] = {
                "total_jobs": len(production),
                "by_status": ContextBuilder._group_by(production, 'status'),
                "recent": production[:5] if len(production) > 5 else production
            }
        
        if kpi:
            context["kpi"] = kpi
        
        return context
    
    @staticmethod
    def build_combined_context(iot_data: Dict, erp_data: Dict) -> Dict[str, Any]:
        """Build combined context from IoT and ERP"""
        return {
            "timestamp": datetime.now().isoformat(),
            "iot": iot_data,
            "erp": erp_data,
            "correlations": ContextBuilder._find_correlations(iot_data, erp_data)
        }
    
    @staticmethod
    def _group_by(data: List[Dict], key: str) -> Dict[str, int]:
        """Group data by key and count"""
        result = {}
        for item in data:
            value = item.get(key, 'unknown')
            result[value] = result.get(value, 0) + 1
        return result
    
    @staticmethod
    def _find_correlations(iot_data: Dict, erp_data: Dict) -> List[str]:
        """Find potential correlations between IoT and ERP data"""
        correlations = []
        
        # Example correlation checks
        if 'statistics' in iot_data and 'kpi' in erp_data:
            temp = iot_data['statistics'].get('current', 0)
            efficiency = erp_data['kpi'].get('production_efficiency', 0)
            
            if temp > 30 and efficiency < 80:
                correlations.append(
                    f"High temperature ({temp}°C) may be affecting production efficiency ({efficiency}%)"
                )
        
        return correlations
    
    @staticmethod
    def summarize_for_prompt(context: Dict) -> str:
        """Summarize context for AI prompt"""
        summary_parts = []
        
        if 'iot' in context:
            iot = context['iot']
            if 'statistics' in iot:
                stats = iot['statistics']
                summary_parts.append(
                    f"IoT: {iot.get('data_points', 0)} data points, "
                    f"current value: {stats.get('current', 0)}, "
                    f"range: {stats.get('min', 0)}-{stats.get('max', 0)}"
                )
        
        if 'erp' in context:
            erp = context['erp']
            if 'kpi' in erp:
                kpi = erp['kpi']
                summary_parts.append(
                    f"ERP KPI: {kpi.get('total_orders', 0)} orders, "
                    f"revenue: Rp{kpi.get('total_revenue', 0):,.0f}, "
                    f"efficiency: {kpi.get('production_efficiency', 0)}%"
                )
        
        return " | ".join(summary_parts)


# Singleton instance
context_builder = ContextBuilder()
