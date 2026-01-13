"""
Helper utilities
Common helper functions
"""

from datetime import datetime, timedelta
from typing import Optional


def parse_time_range(time_range: str) -> tuple:
    """
    Parse time range string (e.g., '24h', '7d', '30d')
    Returns (start_time, end_time)
    """
    end_time = datetime.now()
    
    if time_range.endswith('h'):
        hours = int(time_range[:-1])
        start_time = end_time - timedelta(hours=hours)
    elif time_range.endswith('d'):
        days = int(time_range[:-1])
        start_time = end_time - timedelta(days=days)
    elif time_range.endswith('m'):
        minutes = int(time_range[:-1])
        start_time = end_time - timedelta(minutes=minutes)
    else:
        # Default to 24 hours
        start_time = end_time - timedelta(hours=24)
    
    return start_time, end_time


def format_currency(amount: float, currency: str = "IDR") -> str:
    """Format currency"""
    if currency == "IDR":
        return f"Rp {amount:,.0f}"
    else:
        return f"{currency} {amount:,.2f}"


def calculate_percentage_change(old_value: float, new_value: float) -> float:
    """Calculate percentage change"""
    if old_value == 0:
        return 0.0
    return ((new_value - old_value) / old_value) * 100
