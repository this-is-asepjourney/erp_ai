"""
ERP Data Models
Models untuk data ERP
"""

from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


class Order(BaseModel):
    """Sales order model"""
    order_id: str
    customer_id: str
    order_date: datetime
    status: str
    total_amount: float
    currency: str = "IDR"


class OrderItem(BaseModel):
    """Order item model"""
    item_id: str
    product_id: str
    quantity: int
    unit_price: float
    total_price: float


class InventoryItem(BaseModel):
    """Inventory item model"""
    product_id: str
    product_name: str
    quantity: int
    location: str
    unit: str
    last_updated: datetime


class Production(BaseModel):
    """Production record model"""
    production_id: str
    product_id: str
    quantity: int
    start_time: datetime
    end_time: Optional[datetime] = None
    status: str
    efficiency: Optional[float] = None
