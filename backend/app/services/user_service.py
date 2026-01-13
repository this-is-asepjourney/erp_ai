"""
User Service
Service untuk user management
"""

from typing import Optional, Dict, Any
from datetime import datetime
from app.services.mysql_service import mysql_service
from app.services.auth_service import auth_service


class UserService:
    """User management service"""
    
    def __init__(self):
        self.mysql = mysql_service
    
    def get_user_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """Get user by username"""
        if not self.mysql.conn or not self.mysql.conn.is_connected():
            return None
        
        try:
            cursor = self.mysql.conn.cursor(dictionary=True)
            query = "SELECT * FROM users WHERE username = %s"
            cursor.execute(query, (username,))
            user = cursor.fetchone()
            cursor.close()
            return user
        except Exception as e:
            print(f"❌ Error getting user: {e}")
            return None
    
    def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Get user by email"""
        if not self.mysql.conn or not self.mysql.conn.is_connected():
            return None
        
        try:
            cursor = self.mysql.conn.cursor(dictionary=True)
            query = "SELECT * FROM users WHERE email = %s"
            cursor.execute(query, (email,))
            user = cursor.fetchone()
            cursor.close()
            return user
        except Exception as e:
            print(f"❌ Error getting user: {e}")
            return None
    
    def authenticate_user(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """Authenticate user with username and password"""
        user = self.get_user_by_username(username)
        
        if not user:
            return None
        
        if not user.get('is_active'):
            return None
        
        if not auth_service.verify_password(password, user['password_hash']):
            return None
        
        # Update last login
        self.update_last_login(user['user_id'])
        
        return user
    
    def create_user(self, username: str, email: str, password: str, full_name: str = None, role: str = 'user') -> Optional[int]:
        """Create new user"""
        if not self.mysql.conn or not self.mysql.conn.is_connected():
            return None
        
        # Check if username or email already exists
        if self.get_user_by_username(username):
            raise Exception("Username already exists")
        
        if self.get_user_by_email(email):
            raise Exception("Email already exists")
        
        try:
            cursor = self.mysql.conn.cursor()
            password_hash = auth_service.get_password_hash(password)
            
            query = """
                INSERT INTO users (username, email, password_hash, full_name, role)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(query, (username, email, password_hash, full_name, role))
            self.mysql.conn.commit()
            
            user_id = cursor.lastrowid
            cursor.close()
            
            print(f"✅ Created user: {username}")
            return user_id
        except Exception as e:
            self.mysql.conn.rollback()
            print(f"❌ Error creating user: {e}")
            raise e
    
    def update_last_login(self, user_id: int) -> bool:
        """Update user's last login timestamp"""
        if not self.mysql.conn or not self.mysql.conn.is_connected():
            return False
        
        try:
            cursor = self.mysql.conn.cursor()
            query = "UPDATE users SET last_login = %s WHERE user_id = %s"
            cursor.execute(query, (datetime.now(), user_id))
            self.mysql.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            self.mysql.conn.rollback()
            print(f"❌ Error updating last login: {e}")
            return False
    
    def get_all_users(self) -> list:
        """Get all users"""
        if not self.mysql.conn or not self.mysql.conn.is_connected():
            return []
        
        try:
            cursor = self.mysql.conn.cursor(dictionary=True)
            query = "SELECT user_id, username, email, full_name, role, is_active, created_at, last_login FROM users"
            cursor.execute(query)
            users = cursor.fetchall()
            cursor.close()
            return users
        except Exception as e:
            print(f"❌ Error getting users: {e}")
            return []


# Singleton instance
user_service = UserService()
