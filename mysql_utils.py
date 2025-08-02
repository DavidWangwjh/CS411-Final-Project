import mysql.connector
from datetime import datetime

def get_connection():
    """Get MySQL connection"""
    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="password",
        database="academicworld"
    )

def get_schools():
    """Get all schools from database"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, name FROM university;")
        schools = cursor.fetchall()
        cursor.close()
        conn.close()
        return schools
    except Exception as e:
        print(f"Error getting schools: {e}")
        return []

def get_recently_searched_schools():
    """Get top 3 most recently searched schools"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT id, name 
            FROM university 
            WHERE recently_searched IS NOT NULL 
            ORDER BY recently_searched DESC 
            LIMIT 3
        """)
        schools = cursor.fetchall()
        cursor.close()
        conn.close()
        return schools
    except Exception as e:
        print(f"Error getting recently searched schools: {e}")
        return []

def update_recently_searched(school_name):
    """Update recently_searched for a school"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Set the selected school's recently_searched to current time
        cursor.execute("""
            UPDATE university 
            SET recently_searched = %s 
            WHERE name = %s
        """, (datetime.now(), school_name))
        
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Error updating recently searched: {e}")
        return False

def test_connection():
    """Test database connection"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Database connection error: {e}")
        return False
