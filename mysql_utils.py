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

def get_keyword_analytics_by_school(university_name, limit=50):
    """Get keyword analytics for a specific school"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        # Get school ID first
        cursor.execute("SELECT id FROM university WHERE name = %s", [university_name])
        school_result = cursor.fetchone()
        
        if not school_result:
            return []
        
        school_id = school_result['id']
        
        # Get keyword analytics - count publications by keyword for the school
        cursor.execute("""
            SELECT 
                k.name AS keyword,
                COUNT(DISTINCT p.ID) AS publication_count
            FROM keyword k
            JOIN Publication_Keyword pk ON k.id = pk.keyword_id
            JOIN publication p ON pk.publication_id = p.ID
            JOIN faculty_publication fp ON p.ID = fp.publication_Id
            JOIN faculty f ON fp.faculty_Id = f.id
            WHERE f.university_id = %s
            GROUP BY k.id, k.name
            ORDER BY publication_count DESC
            LIMIT %s
        """, [school_id, limit])
        
        keywords = cursor.fetchall()
        cursor.close()
        conn.close()
        return keywords
    except Exception as e:
        print(f"Error getting keyword analytics: {e}")
        return []

def create_publication_trends_view():
    """Create the publication trends view"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Create the view for publication trends
        cursor.execute("""
            CREATE OR REPLACE VIEW pubs_by_year_per_school AS
            SELECT
                f.university_id,
                p.year AS publication_year,
                COUNT(DISTINCT p.ID) AS publication_count
            FROM publication p
            JOIN faculty_publication fp ON p.ID = fp.publication_Id
            JOIN faculty f ON fp.faculty_Id = f.id
            WHERE p.year IS NOT NULL
            GROUP BY f.university_id, p.year
        """)
        
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Error creating publication trends view: {e}")
        return False

def get_publication_trends_by_school(university_name):
    """Get publication trends for a specific school"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        # Get school ID first
        cursor.execute("SELECT id FROM university WHERE name = %s", [university_name])
        school_result = cursor.fetchone()
        
        if not school_result:
            return []
        
        school_id = school_result['id']
        
        # Get publication trends
        cursor.execute("""
            SELECT
                publication_year,
                publication_count
            FROM pubs_by_year_per_school
            WHERE university_id = %s
            ORDER BY publication_year
        """, [school_id])
        
        trends = cursor.fetchall()
        cursor.close()
        conn.close()
        return trends
    except Exception as e:
        print(f"Error getting publication trends: {e}")
        return []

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
                f.phone,
                f.photo_url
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

def create_peer_school_procedures():
    """Create stored procedures for peer school analysis"""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # 1) Drop existing
        cursor.execute("DROP PROCEDURE IF EXISTS get_peer_schools_by_faculty_kw;")

        # 2) Create new procedure
        cursor.execute("""
        CREATE PROCEDURE get_peer_schools_by_faculty_kw(IN in_school_id INT)
        BEGIN
          SELECT 
            u.id,
            u.name,
            COUNT(DISTINCT fk.keyword_id) AS score
          FROM faculty f
          JOIN faculty_keyword fk 
            ON f.id = fk.faculty_id
          JOIN faculty_keyword fk2 
            ON fk.keyword_id = fk2.keyword_id
          JOIN faculty f2 
            ON fk2.faculty_id = f2.id
          JOIN university u 
            ON f2.university_id = u.id
          WHERE f.university_id = in_school_id
            AND u.id <> in_school_id
          GROUP BY u.id, u.name
          ORDER BY score DESC
          LIMIT 10;
        END;
        """)
        
        conn.commit()
        cursor.close()
        conn.close()
        print("Peer school procedure created successfully")
        return True

    except Exception as e:
        print(f"Error creating peer school procedures: {e}")
        return False


def get_peer_schools_by_faculty_keywords(school_name):
    """Get peer schools based on faculty keyword overlap using stored procedure"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        # 1) Resolve the ID
        cursor.execute("SELECT id FROM university WHERE name = %s", (school_name,))
        row = cursor.fetchone()
        if not row:
            return []
        school_id = row['id']

        # 2) Call the procedure
        cursor.callproc('get_peer_schools_by_faculty_kw', (school_id,))

        # 3) Fetch the result set
        #    mysql-connector-python requires iterating stored_results()
        results = []
        for result in cursor.stored_results():
            results.extend(result.fetchall())

        cursor.close()
        conn.close()
        return results

    except Exception as e:
        print(f"Error getting peer schools by faculty keywords: {e}")
        return []

