"""
ERP API Endpoints
Endpoints untuk data ERP dari MySQL
"""

from fastapi import APIRouter, HTTPException
from typing import List, Optional
from app.services.mysql_service import mysql_service

router = APIRouter()


@router.get("/orders")
async def get_orders(status: Optional[str] = None, limit: int = 100):
    """Get sales orders"""
    try:
        orders = mysql_service.get_orders(status=status, limit=limit)
        
        # Convert datetime to string
        for order in orders:
            for key in ['order_date', 'created_at', 'updated_at']:
                if key in order and order[key]:
                    order[key] = order[key].isoformat()
        
        return {
            "orders": orders,
            "count": len(orders),
            "status_filter": status
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching orders: {str(e)}")


@router.get("/orders/{order_id}")
async def get_order_detail(order_id: str):
    """Get order detail"""
    try:
        order = mysql_service.get_order_detail(order_id)
        
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")
        
        # Convert datetime to string
        for key in ['order_date', 'created_at', 'updated_at']:
            if key in order and order[key]:
                order[key] = order[key].isoformat()
        
        # Convert items datetime
        if 'items' in order:
            for item in order['items']:
                if 'created_at' in item and item['created_at']:
                    item['created_at'] = item['created_at'].isoformat()
        
        return order
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching order detail: {str(e)}")


@router.get("/inventory")
async def get_inventory(location: Optional[str] = None):
    """Get inventory data"""
    try:
        inventory = mysql_service.get_inventory(location=location)
        
        # Convert datetime to string
        for item in inventory:
            if 'last_updated' in item and item['last_updated']:
                item['last_updated'] = item['last_updated'].isoformat()
        
        return {
            "inventory": inventory,
            "total_items": len(inventory),
            "location": location
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching inventory: {str(e)}")


@router.get("/production")
async def get_production(limit: int = 100):
    """Get production data"""
    try:
        production = mysql_service.get_production(limit=limit)
        
        # Convert datetime to string
        for prod in production:
            for key in ['start_time', 'end_time', 'created_at']:
                if key in prod and prod[key]:
                    prod[key] = prod[key].isoformat()
        
        return {
            "production": production,
            "count": len(production)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching production: {str(e)}")


@router.get("/kpi")
async def get_kpi():
    """Get ERP KPIs"""
    try:
        kpi = mysql_service.get_kpi()
        return kpi
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculating KPIs: {str(e)}")
