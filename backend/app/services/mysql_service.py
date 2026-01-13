"""
MySQL Service
Service untuk query data ERP dari MySQL
"""

import mysql.connector
from mysql.connector import Error
from app.core.config import settings
from typing import List, Optional, Dict, Any


class MySQLService:
    """Service untuk MySQL ERP operations"""
    
    def __init__(self):
        self.conn = None
    
    def connect(self):
        """Connect to MySQL"""
        try:
            self.conn = mysql.connector.connect(
                host=settings.MYSQL_HOST,
                port=settings.MYSQL_PORT,
                database=settings.MYSQL_DB,
                user=settings.MYSQL_USER,
                password=settings.MYSQL_PASSWORD,
                autocommit=False
            )
            print("Connected to MySQL")
            return True
        except Error as e:
            print(f"Failed to connect to MySQL: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from MySQL"""
        if self.conn and self.conn.is_connected():
            self.conn.close()
            print("Disconnected from MySQL")
    
    def get_orders(self, status: Optional[str] = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Get sales orders"""
        if not self.conn or not self.conn.is_connected():
            raise Exception("Not connected to MySQL")
        
        query = "SELECT * FROM orders"
        params = []
        
        if status:
            query += " WHERE status = %s"
            params.append(status)
        
        query += " ORDER BY order_date DESC LIMIT %s"
        params.append(limit)
        
        try:
            cursor = self.conn.cursor(dictionary=True)
            cursor.execute(query, params)
            results = cursor.fetchall()
            cursor.close()
            return results
        except Error as e:
            print(f"Error querying orders: {e}")
            return []
    
    def get_order_detail(self, order_id: str) -> Optional[Dict[str, Any]]:
        """Get order detail with items"""
        if not self.conn or not self.conn.is_connected():
            raise Exception("Not connected to MySQL")
        
        try:
            cursor = self.conn.cursor(dictionary=True)
            
            # Get order
            cursor.execute("SELECT * FROM orders WHERE order_id = %s", (order_id,))
            order = cursor.fetchone()
            
            if not order:
                cursor.close()
                return None
            
            # Get order items
            cursor.execute("""
                SELECT oi.*, p.product_name 
                FROM order_items oi
                JOIN products p ON oi.product_id = p.product_id
                WHERE oi.order_id = %s
            """, (order_id,))
            items = cursor.fetchall()
            
            cursor.close()
            
            order['items'] = items
            return order
        except Error as e:
            print(f"Error querying order detail: {e}")
            return None
    
    def get_inventory(self, location: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get inventory data"""
        if not self.conn or not self.conn.is_connected():
            raise Exception("Not connected to MySQL")
        
        query = """
            SELECT i.*, p.product_name, p.category, p.unit
            FROM inventory i
            JOIN products p ON i.product_id = p.product_id
        """
        params = []
        
        if location:
            query += " WHERE i.location = %s"
            params.append(location)
        
        try:
            cursor = self.conn.cursor(dictionary=True)
            cursor.execute(query, params)
            results = cursor.fetchall()
            cursor.close()
            return results
        except Error as e:
            print(f"Error querying inventory: {e}")
            return []
    
    def get_production(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get production data"""
        if not self.conn or not self.conn.is_connected():
            raise Exception("Not connected to MySQL")
        
        query = """
            SELECT pr.*, p.product_name
            FROM production pr
            JOIN products p ON pr.product_id = p.product_id
            ORDER BY pr.start_time DESC
            LIMIT %s
        """
        
        try:
            cursor = self.conn.cursor(dictionary=True)
            cursor.execute(query, (limit,))
            results = cursor.fetchall()
            cursor.close()
            return results
        except Error as e:
            print(f"Error querying production: {e}")
            return []
    
    def get_kpi(self) -> Dict[str, Any]:
        """Calculate ERP KPIs"""
        if not self.conn or not self.conn.is_connected():
            raise Exception("Not connected to MySQL")
        
        try:
            cursor = self.conn.cursor(dictionary=True)
            
            # Total orders
            cursor.execute("SELECT COUNT(*) as total FROM orders")
            total_orders = cursor.fetchone()['total']
            
            # Total revenue
            cursor.execute("SELECT SUM(total_amount) as total FROM orders WHERE status = 'completed'")
            result = cursor.fetchone()
            total_revenue = float(result['total']) if result['total'] else 0
            
            # Inventory value
            cursor.execute("""
                SELECT SUM(i.quantity * p.unit_price) as total
                FROM inventory i
                JOIN products p ON i.product_id = p.product_id
            """)
            result = cursor.fetchone()
            inventory_value = float(result['total']) if result['total'] else 0
            
            # Production efficiency (average)
            cursor.execute("""
                SELECT AVG(efficiency) as avg_efficiency
                FROM production
                WHERE efficiency IS NOT NULL AND status = 'completed'
            """)
            result = cursor.fetchone()
            production_efficiency = float(result['avg_efficiency']) if result['avg_efficiency'] else 0
            
            cursor.close()
            
            return {
                "total_orders": total_orders,
                "total_revenue": total_revenue,
                "inventory_value": inventory_value,
                "production_efficiency": round(production_efficiency, 2)
            }
        except Error as e:
            print(f"Error calculating KPIs: {e}")
            return {
                "total_orders": 0,
                "total_revenue": 0,
                "inventory_value": 0,
                "production_efficiency": 0
            }
    
    def execute_query(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        """Execute custom query"""
        if not self.conn or not self.conn.is_connected():
            raise Exception("Not connected to MySQL")
        
        try:
            cursor = self.conn.cursor(dictionary=True)
            cursor.execute(query, params)
            results = cursor.fetchall()
            cursor.close()
            return results
        except Error as e:
            print(f"Error executing query: {e}")
            return []


# Singleton instance
mysql_service = MySQLService()
