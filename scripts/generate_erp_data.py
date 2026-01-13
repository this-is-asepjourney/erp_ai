#!/usr/bin/env python3
"""
ERP Data Generator
Generate sample ERP transactions for testing
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime, timedelta
import random
import sys


class ERPDataGenerator:
    """Generate sample ERP data"""
    
    def __init__(self, host='localhost', port=3306, database='erp_data', 
                 user='erp_user', password='password'):
        self.config = {
            'host': host,
            'port': port,
            'database': database,
            'user': user,
            'password': password
        }
        self.conn = None
        
        # Sample products (should exist in database)
        self.products = ['PROD001', 'PROD002', 'PROD003', 'PROD004']
        self.customers = ['CUST001', 'CUST002', 'CUST003']
        self.locations = ['warehouse_1', 'warehouse_2']
        self.order_statuses = ['pending', 'processing', 'completed', 'cancelled']
    
    def connect(self):
        """Connect to MySQL"""
        try:
            self.conn = mysql.connector.connect(**self.config)
            print(f"✅ Connected to MySQL at {self.config['host']}:{self.config['port']}")
            return True
        except Error as e:
            print(f"❌ Failed to connect to MySQL: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from MySQL"""
        if self.conn and self.conn.is_connected():
            self.conn.close()
            print("✅ Disconnected from MySQL")
    
    def generate_order(self):
        """Generate a random order"""
        order_id = f"ORD{random.randint(1000, 9999)}"
        customer_id = random.choice(self.customers)
        order_date = datetime.now() - timedelta(days=random.randint(0, 30))
        status = random.choice(self.order_statuses)
        
        # Generate order items
        num_items = random.randint(1, 3)
        items = []
        total_amount = 0
        
        for _ in range(num_items):
            product_id = random.choice(self.products)
            quantity = random.randint(1, 10)
            unit_price = random.choice([50000, 75000, 100000, 150000])
            total_price = quantity * unit_price
            total_amount += total_price
            
            items.append({
                'product_id': product_id,
                'quantity': quantity,
                'unit_price': unit_price,
                'total_price': total_price
            })
        
        return {
            'order_id': order_id,
            'customer_id': customer_id,
            'order_date': order_date,
            'status': status,
            'total_amount': total_amount,
            'items': items
        }
    
    def insert_order(self, order):
        """Insert order to database"""
        if not self.conn or not self.conn.is_connected():
            return False
        
        try:
            cursor = self.conn.cursor()
            
            # Insert order
            order_query = """
                INSERT INTO orders (order_id, customer_id, order_date, status, total_amount, currency)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            cursor.execute(order_query, (
                order['order_id'],
                order['customer_id'],
                order['order_date'],
                order['status'],
                order['total_amount'],
                'IDR'
            ))
            
            # Insert order items
            item_query = """
                INSERT INTO order_items (order_id, product_id, quantity, unit_price, total_price)
                VALUES (%s, %s, %s, %s, %s)
            """
            for item in order['items']:
                cursor.execute(item_query, (
                    order['order_id'],
                    item['product_id'],
                    item['quantity'],
                    item['unit_price'],
                    item['total_price']
                ))
            
            self.conn.commit()
            cursor.close()
            
            print(f"✅ Created order {order['order_id']}: Rp{order['total_amount']:,.0f} ({len(order['items'])} items)")
            return True
            
        except Error as e:
            self.conn.rollback()
            print(f"❌ Error inserting order: {e}")
            return False
    
    def update_inventory(self):
        """Update random inventory quantities"""
        if not self.conn or not self.conn.is_connected():
            return False
        
        try:
            cursor = self.conn.cursor()
            
            for product_id in self.products:
                for location in self.locations:
                    # Random quantity change
                    change = random.randint(-10, 20)
                    
                    query = """
                        UPDATE inventory 
                        SET quantity = GREATEST(0, quantity + %s)
                        WHERE product_id = %s AND location = %s
                    """
                    cursor.execute(query, (change, product_id, location))
            
            self.conn.commit()
            cursor.close()
            print("✅ Updated inventory quantities")
            return True
            
        except Error as e:
            self.conn.rollback()
            print(f"❌ Error updating inventory: {e}")
            return False
    
    def generate_batch(self, count=10):
        """Generate multiple orders"""
        if not self.connect():
            return
        
        print(f"\n📦 Generating {count} orders...\n")
        
        success_count = 0
        for i in range(count):
            order = self.generate_order()
            if self.insert_order(order):
                success_count += 1
            
            if (i + 1) % 5 == 0:
                print(f"   Progress: {i+1}/{count}")
        
        # Update inventory
        print()
        self.update_inventory()
        
        print(f"\n✅ Generated {success_count}/{count} orders successfully")
        
        self.disconnect()


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Generate ERP test data')
    parser.add_argument('--host', default='localhost', help='MySQL host')
    parser.add_argument('--port', type=int, default=3306, help='MySQL port')
    parser.add_argument('--database', default='erp_data', help='Database name')
    parser.add_argument('--user', default='erp_user', help='MySQL user')
    parser.add_argument('--password', default='password', help='MySQL password')
    parser.add_argument('--count', type=int, default=10, help='Number of orders to generate')
    
    args = parser.parse_args()
    
    generator = ERPDataGenerator(
        host=args.host,
        port=args.port,
        database=args.database,
        user=args.user,
        password=args.password
    )
    
    generator.generate_batch(count=args.count)


if __name__ == '__main__':
    main()
