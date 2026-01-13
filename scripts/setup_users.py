#!/usr/bin/env python3
"""
Setup Users Table
Initialize users table in MySQL database
"""

import mysql.connector
from mysql.connector import Error
import sys


def setup_users_table():
    """Setup users table and create default admin account"""
    try:
        # Connect to MySQL
        conn = mysql.connector.connect(
            host='localhost',
            port=3306,
            database='erp_data',
            user='erp_user',
            password='password'
        )
        
        if conn.is_connected():
            print("✅ Connected to MySQL")
            cursor = conn.cursor()
            
            # Read and execute users.sql
            print("\n📋 Creating users table...")
            with open('../database/mysql/users.sql', 'r') as f:
                sql_commands = f.read()
            
            # Execute each statement
            for statement in sql_commands.split(';'):
                statement = statement.strip()
                if statement and not statement.startswith('--'):
                    try:
                        cursor.execute(statement)
                    except Error as e:
                        if 'already exists' not in str(e).lower():
                            print(f"⚠️  Warning: {e}")
            
            conn.commit()
            
            # Verify users table
            cursor.execute("SELECT COUNT(*) FROM users")
            count = cursor.fetchone()[0]
            
            print(f"✅ Users table setup complete!")
            print(f"   Total users: {count}")
            
            if count > 0:
                cursor.execute("SELECT username, role, email FROM users")
                users = cursor.fetchall()
                print("\n👥 Existing users:")
                for user in users:
                    print(f"   - {user[0]} ({user[1]}) - {user[2]}")
            
            cursor.close()
            conn.close()
            
            print("\n🎉 Setup complete!")
            print("\n📝 Default Account:")
            print("   Username: admin")
            print("   Password: admin123")
            print("   Role: admin")
            print("\n🔐 Login at: http://localhost:8000/api/auth/login")
            
            return True
            
    except Error as e:
        print(f"❌ Error: {e}")
        return False


def test_login():
    """Test login with default account"""
    import requests
    import json
    
    print("\n🧪 Testing login endpoint...")
    
    try:
        response = requests.post(
            'http://localhost:8000/api/auth/login',
            json={
                'username': 'admin',
                'password': 'admin123'
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Login successful!")
            print(f"   Token: {data['access_token'][:50]}...")
            print(f"   User: {data['user']['username']} ({data['user']['role']})")
            return True
        else:
            print(f"❌ Login failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"⚠️  Could not test login: {e}")
        print("   Make sure backend is running: python -m app.main")
        return False


if __name__ == '__main__':
    print("="*60)
    print("🔧 ERP AI - User Setup")
    print("="*60)
    
    success = setup_users_table()
    
    if success:
        print("\n" + "="*60)
        choice = input("Test login endpoint? (y/n): ").strip().lower()
        if choice == 'y':
            test_login()
    
    sys.exit(0 if success else 1)
