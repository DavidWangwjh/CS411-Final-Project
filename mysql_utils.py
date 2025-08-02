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

def get_faculty_by_university(university_name, name_filter=None, position_filter=None, research_filter=None):
    """Get faculty from the selected university with optional filters"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        # Query to get faculty from the selected university
        query = """
            SELECT 
                f.name,
                f.position,
                f.research_interest,
                f.email,
                f.phone
            FROM faculty f
            JOIN university u ON f.university_id = u.id
            WHERE u.name = %s
        """
        params = [university_name]
        
        if name_filter:
            query += " AND f.name LIKE %s"
            params.append(f"%{name_filter}%")
        
        if position_filter:
            query += " AND f.position LIKE %s"
            params.append(f"%{position_filter}%")
        
        if research_filter:
            query += " AND f.research_interest LIKE %s"
            params.append(f"%{research_filter}%")
        
        query += " ORDER BY f.name"
        
        cursor.execute(query, params)
        faculty = cursor.fetchall()
        cursor.close()
        conn.close()
        return faculty
    except Exception as e:
        print(f"Error getting faculty: {e}")
        return []

def get_faculty_positions_by_university(university_name):
    """Get unique faculty positions for the selected university"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT DISTINCT f.position
            FROM faculty f
            JOIN university u ON f.university_id = u.id
            WHERE u.name = %s
            ORDER BY f.position
        """, [university_name])
        positions = [row[0] for row in cursor.fetchall()]
        cursor.close()
        conn.close()
        return positions
    except Exception as e:
        print(f"Error getting faculty positions: {e}")
        return []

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
