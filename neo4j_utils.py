from neo4j import GraphDatabase

def get_connection():
    """Get Neo4j connection"""
    try:
        driver = GraphDatabase.driver(
            "bolt://localhost:7687",
            auth=("neo4j", "password")
        )
        return driver
    except Exception as e:
        print(f"Error connecting to Neo4j: {e}")
        return None

def get_collaboration_network(professor_name, limit=10):
    """Get top co-authors for a given professor"""
    try:
        driver = get_connection()
        if not driver:
            return []
        
        with driver.session(database="academicworld") as session:
            result = session.run("""
                MATCH (f:FACULTY {name: $name})-[:PUBLISH]->(pub:PUBLICATION)<-[:PUBLISH]-(collab:FACULTY)
                WHERE collab.name <> $name
                OPTIONAL MATCH (collab)-[:AFFILIATION_WITH]->(i:INSTITUTE)
                RETURN 
                    collab.id AS faculty_id,
                    collab.name AS faculty_name,
                    collab.position AS faculty_position,
                    collab.photoUrl AS faculty_photo_url,
                    collab.email AS faculty_email,
                    collab.phone AS faculty_phone,
                    i.name AS institute_name,
                    COUNT(pub) AS collaboration_count
                ORDER BY collaboration_count DESC
                LIMIT $limit
            """, name=professor_name, limit=limit)
            
            collaborations = []
            for record in result:
                collaborations.append({
                    'faculty_id': record['faculty_id'],
                    'faculty_name': record['faculty_name'],
                    'faculty_position': record['faculty_position'],
                    'faculty_photo_url': record['faculty_photo_url'],
                    'faculty_email': record['faculty_email'],
                    'faculty_phone': record['faculty_phone'],
                    'institute_name': record['institute_name'],
                    'collaboration_count': record['collaboration_count']
                })
            
            driver.close()
            return collaborations
            
    except Exception as e:
        print(f"Error getting collaboration network: {e}")
        return []

def get_faculty_names_by_school(school_name):
    """Get faculty names from a specific school"""
    try:
        driver = get_connection()
        if not driver:
            return []
        
        with driver.session(database="academicworld") as session:
            result = session.run("""
                MATCH (f:FACULTY)-[:AFFILIATION_WITH]->(i:INSTITUTE {name: $school_name})
                RETURN f.name AS name
                ORDER BY name
            """, school_name=school_name)
            
            names = []
            for record in result:
                names.append(record['name'])
            
            driver.close()
            return names
            
    except Exception as e:
        print(f"Error getting faculty names by school: {e}")
        return []

def test_connection():
    """Test Neo4j connection"""
    try:
        driver = get_connection()
        if not driver:
            return False
        
        with driver.session(database="academicworld") as session:
            result = session.run("RETURN 1")
            result.single()
            driver.close()
            return True
    except Exception as e:
        print(f"Neo4j connection error: {e}")
        return False
