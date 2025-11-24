#!/usr/bin/env python3
"""
Test script to verify Supabase database connection
"""

import os
import psycopg2
import psycopg2.extras
from app import get_db_connection, DBConn

def test_supabase_connection():
    """Test Supabase database connection"""
    print("Testing Supabase database connection...")
    
    # Try to get database connection
    try:
        conn = get_db_connection()
        print(f"Database connection successful!")
        print(f"Connection type: {'PostgreSQL' if conn.is_postgres else 'SQLite'}")
        
        # Test executing a simple query
        cursor = conn.conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()
        print(f"Database version: {version[0] if version else 'Unknown'}")
        
        # Close connection
        if hasattr(conn.conn, 'close'):
            conn.conn.close()
            
        print("Test completed successfully!")
        return True
        
    except Exception as e:
        print(f"Database connection failed: {str(e)}")
        return False

if __name__ == "__main__":
    test_supabase_connection()