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
        print("Publication trend view created successfully")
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
                f.id,
                f.name,
                f.position,
                f.research_interest,
                f.email,
                f.phone,
                f.photo_url,
                f.favorite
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

def get_faculty_favorite_status(faculty_id):
    """Get favorite status for a specific faculty member"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = """
            SELECT f.favorite
            FROM faculty f
            WHERE f.id = %s
        """
        
        cursor.execute(query, [faculty_id])
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        
        return result['favorite'] if result else False
    except Exception as e:
        print(f"Error getting faculty favorite status: {e}")
        return False

def toggle_faculty_favorite(faculty_id):
    """Directly toggle faculty favorite status without fetching current state"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Directly toggle the favorite status using SQL NOT
        cursor.execute("""
            UPDATE faculty 
            SET favorite = NOT favorite 
            WHERE id = %s
        """, (faculty_id,))
        
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Error toggling faculty favorite: {e}")
        return False


def create_recently_searched_column():
    """Ensure the recently_searched column exists in the university table"""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Check if recently_searched column exists
        cursor.execute("""
            SELECT COLUMN_NAME
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_SCHEMA = 'academicworld'
              AND TABLE_NAME   = 'university'
              AND COLUMN_NAME  = 'recently_searched'
        """)

        if not cursor.fetchone():
            # Add recently_searched column if it doesn't exist
            cursor.execute("""
                ALTER TABLE university
                  ADD COLUMN recently_searched DATETIME NULL DEFAULT NULL
            """)
            print("Added recently_searched column to university table")
        else:
            print("recently_searched column already exists")

        conn.commit()
        cursor.close()
        conn.close()
        return True

    except Exception as e:
        print(f"Error ensuring recently_searched column exists: {e}")
        return False


def create_favorite_column():
    """Ensure the favorite column exists in the faculty table"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Check if favorite column exists
        cursor.execute("""
            SELECT COLUMN_NAME 
            FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_SCHEMA = 'academicworld' 
            AND TABLE_NAME = 'faculty' 
            AND COLUMN_NAME = 'favorite'
        """)
        
        if not cursor.fetchone():
            # Add favorite column if it doesn't exist
            cursor.execute("""
                ALTER TABLE faculty 
                ADD COLUMN favorite BOOLEAN DEFAULT FALSE
            """)
            print("Added favorite column to faculty table")
        else:
            print("Favorite column already exists")
        
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Error ensuring favorite column exists: {e}")
        return False

def get_all_favorite_faculty():
    """Get all favorite faculty regardless of university"""
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        
        query = """
        SELECT f.id, f.name, f.position, f.research_interest, f.email, f.phone, 
               f.photo_url, f.favorite, u.name as institute_name
        FROM faculty f
        JOIN university u ON f.university_id = u.id
        WHERE f.favorite = TRUE
        ORDER BY f.name
        """
        
        cursor.execute(query)
        results = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        return results
    except Exception as e:
        print(f"Error getting all favorite faculty: {e}")
        return []

def create_mysql_indexes():
    """Create performance indexes for frequently queried columns"""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # List of indexes to create
        indexes = [
            ("idx_faculty_name", "faculty", "name"),
            ("idx_faculty_university_id", "faculty", "university_id"),
            ("idx_faculty_favorite", "faculty", "favorite"),
            ("idx_university_name", "university", "name"),
            ("idx_faculty_publication_faculty_id", "faculty_publication", "faculty_Id")
        ]

        created_count = 0
        for index_name, table_name, column_name in indexes:
            try:
                # Check if index already exists
                cursor.execute("""
                    SELECT COUNT(*) 
                    FROM information_schema.statistics 
                    WHERE table_schema = 'academicworld' 
                    AND table_name = %s 
                    AND index_name = %s
                """, (table_name, index_name))
                
                if cursor.fetchone()[0] == 0:
                    # Create the index
                    cursor.execute(f"CREATE INDEX {index_name} ON {table_name}({column_name})")
                    created_count += 1
                    print(f"Created index: {index_name}")
                else:
                    print(f"Index already exists: {index_name}")
                    
            except Exception as e:
                print(f"Error creating index {index_name}: {e}")
                continue

        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"MySQL indexes creation completed. Created {created_count} new indexes.")
        return True

    except Exception as e:
        print(f"Error creating MySQL indexes: {e}")
        return False

