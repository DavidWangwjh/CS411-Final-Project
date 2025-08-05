from pymongo import MongoClient
import logging

def get_connection():
    """Get MongoDB connection"""
    try:
        client = MongoClient('mongodb://localhost:27017/')
        return client
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        return None

def get_keyword_analytics_by_school_mongodb(university_name, limit=50):
    """Get keyword analytics for a specific school using MongoDB"""
    try:
        client = get_connection()
        if not client:
            return []
        
        db = client.academicworld
        
        # Aggregate keywords for the specific university
        pipeline = [
            # Match faculty from the specific university
            {"$match": {"affiliation.name": university_name}},
            # Unwind the keywords array to work with individual keywords
            {"$unwind": "$keywords"},
            # Group by keyword name and calculate statistics
            {"$group": {
                "_id": "$keywords.name",
                "publication_count": {"$sum": 1},  # Count faculty with this keyword
                "total_score": {"$sum": "$keywords.score"},
                "avg_score": {"$avg": "$keywords.score"},
                "faculty_count": {"$addToSet": "$name"}  # Get unique faculty names
            }},
            # Add faculty count
            {"$addFields": {
                "faculty_count": {"$size": "$faculty_count"}
            }},
            # Sort by total score descending
            {"$sort": {"total_score": -1}},
            # Limit results
            {"$limit": limit}
        ]
        
        results = list(db.faculty.aggregate(pipeline))
        
        # Transform to match expected format
        keywords_data = []
        for result in results:
            keywords_data.append({
                'keyword': result['_id'],
                'publication_count': result['publication_count'],
                'total_score': result['total_score'],
                'avg_score': result['avg_score'],
                'faculty_count': result['faculty_count']
            })
        
        client.close()
        return keywords_data
        
    except Exception as e:
        print(f"Error getting keyword analytics from MongoDB: {e}")
        return []

def get_all_keywords_mongodb(limit=50):
    """Get keyword analytics across all schools using MongoDB"""
    try:
        client = get_connection()
        if not client:
            return []
        
        db = client.academicworld
        
        # Aggregate keywords across all universities
        pipeline = [
            # Unwind the keywords array
            {"$unwind": "$keywords"},
            # Group by keyword name and calculate statistics
            {"$group": {
                "_id": "$keywords.name",
                "publication_count": {"$sum": 1},
                "total_score": {"$sum": "$keywords.score"},
                "avg_score": {"$avg": "$keywords.score"},
                "universities": {"$addToSet": "$affiliation.name"}
            }},
            # Add university count
            {"$addFields": {
                "university_count": {"$size": "$universities"}
            }},
            # Sort by total score descending
            {"$sort": {"total_score": -1}},
            # Limit results
            {"$limit": limit}
        ]
        
        results = list(db.faculty.aggregate(pipeline))
        
        # Transform to match expected format
        keywords_data = []
        for result in results:
            keywords_data.append({
                'keyword': result['_id'],
                'publication_count': result['publication_count'],
                'total_score': result['total_score'],
                'avg_score': result['avg_score'],
                'university_count': result['university_count']
            })
        
        client.close()
        return keywords_data
        
    except Exception as e:
        print(f"Error getting all keywords from MongoDB: {e}")
        return []

def get_faculty_by_keyword_mongodb(keyword_name, limit=20):
    """Get faculty who specialize in a specific keyword"""
    try:
        client = get_connection()
        if not client:
            return []
        
        db = client.academicworld
        
        # Find faculty with the specific keyword
        pipeline = [
            # Match faculty with the keyword
            {"$match": {"keywords.name": keyword_name}},
            # Project relevant fields
            {"$project": {
                "id": 1,
                "name": 1,
                "position": 1,
                "affiliation": 1,
                "photoUrl": 1,
                "keyword_score": {
                    "$filter": {
                        "input": "$keywords",
                        "cond": {"$eq": ["$$this.name", keyword_name]}
                    }
                }
            }},
            # Unwind keyword_score array
            {"$unwind": "$keyword_score"},
            # Sort by keyword score
            {"$sort": {"keyword_score.score": -1}},
            # Limit results
            {"$limit": limit}
        ]
        
        results = list(db.faculty.aggregate(pipeline))
        
        # Transform to faculty format
        faculty_list = []
        for result in results:
            faculty_list.append({
                'id': result.get('id', 0),
                'name': result['name'],
                'position': result.get('position', ''),
                'university_name': result.get('affiliation', {}).get('name', ''),
                'photo_url': result.get('photoUrl', ''),
                'keyword_score': result['keyword_score']['score']
            })
        
        client.close()
        return faculty_list
        
    except Exception as e:
        print(f"Error getting faculty by keyword from MongoDB: {e}")
        return []

def test_connection():
    """Test MongoDB connection"""
    try:
        client = get_connection()
        if not client:
            return False
        
        # Test the connection
        db = client.academicworld
        db.faculty.find_one()
        client.close()
        return True
    except Exception as e:
        print(f"MongoDB connection error: {e}")
        return False
