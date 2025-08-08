# Personal Research Explorer

## Purpose
### Application Scenario
The **Personal Research Explorer** is designed for graduate students, academic researchers and institutions who need to explore and analyze various data across universities. It serves as a comprehensive platform for discovering faculty profiles, uncovering collaboration opportunities, and understanding each school's research keywords and publication trends.

### Target Users
- **Graduate Students** exploring potential advisors and research opportunities
- **Academic Researchers** looking for collaborators and understanding research trends
- **University Administrators** recruiting new faculty members and discovering peer schools

### Objectives
- **Data Integration**: Provide seamless access to faculty, institution, publication, and keyword data across multiple databases (MySQL, Neo4j, MongoDB)
- **Comprehensive Faculty Exploration**: Offer search and filter faculty members, find collaboration history, and bookmark favorite faculty for future references
- **Comparative Analysis**: Facilitate comparison of publication trends and research keywords across universities
- **User Experience**: Deliver a modern, responsive interface that makes complex academic data accessible

## Demo
[Video Demo - Personal Research Explorer](https://mediaspace.illinois.edu/media/t/1_xj0up8dw)

## Installation
1. Clone this repository:
   ```
   git clone https://github.com/CS411DSO-SU25/DavidWang.git
   ```
2. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Ensure MySQL, Neo4j, and MongoDB are running and using the AcademicWorld dataset.
4. Update database connection settings in the utility scripts if needed.
5. Run the application:
   ```
   python3 app.py
   ```

## Usage
Open your browser and go to `http://localhost:8000` (or the port you specified in app.py). Once the page loads, look at the top right corner, all three databases should have a check mark next to it. If not, please make sure your databases are running and using the port specified in the corresponding utility file.

#### Widget 0 - School Selector
Use the school selector or click on the most recently searched school to select a university.

#### Widget 1 - Faculty Discovery
View a list of faculty profiles from the selected university. Expand filters to filter by name, position, and research interest. Click ☆/★ to add/remove a faculty to your favorite list.

#### Widget 2 - Collaboration Network
Select a faculty to see their top 10 collaborators and the number of collaborations. Click ☆/★ to add/remove a faculty to your favorite list.

#### Widget 3 - Favorite Faculty
View a list of your favorite faculty profiles. Click ★ to remove a faculty from your favorite list.

#### Widget 4 - Keyword Analytics
View the top 50 keywords from all universities and from the selected university. This is ranked by the total keyword score of all faculty from all universities and from the selected university.

#### Widget 5 - Publication Trends
View the publication trend for the selected school in a scatter plot.

#### Widget 6 - Peer-School Comparison
View the top 10 peer schools for the selected university in a bar chart.

## Design

### Main Application (`app.py`)
- Used Dash to set up the frontend layout of the application.
- Implemented global callback functions to handle global states change and initial loads.
- Displays database connection statuses

### Database Utilities
- **MySQL (`mysql_utils.py`)**: Primary relational database for querying faculty, publications, and universities
- **Neo4j (`neo4j_utils.py`)**: Graph database for querying faculty collaboration network
- **MongoDB (`mongodb_utils.py`)**: Document database for querying and calculating keyword scores across universities

### Components Breakdown

#### <u>Widget 0: School Selector (`widget0.py`)</u>
![image of widget0](<assets/widget0.png>)
**Purpose**: Global school selection and convenient recently searched schools buttons

**Key Features**:
- Dropdown Selector: Scroll through the dropdown menu or enter university name to choose a university to explore
- Recently Searched
  - Displays a list of 3 most recently searched schools as clickable buttons
  - Clicking a recent school instantly updates the selection and refreshes all dependent widgets
  - Every search automatically updates the 3 most recently searched schools


#### <u>Widget 1: Faculty Discovery (`widget1.py`)</u>
![image of widget1](<assets/widget1.png>)
**Purpose**: Interactive faculty exploration with filtering capabilities

**Key Features**:
- Collapsible Filters
  - Toggle button to show/hide advanced filtering options
  - Filter by faculty name, position, and research interests
  - Dynamic filtering as users type
- Faculty Profiles
  - Displays a list of faculty profiles from the selected university that match the filters
  - Click the yellow star button to favorite/unfavorite a faculty

#### <u>Widget 2: Collaboration Network (`widget2.py`)</u>
![image of widget2](<assets/widget2.png>)
**Purpose**: Explore a faculty's collaboration network

**Key Features**:
- Professor Selection
  - Dropdown menu populated with all faculty from selected school
  - Click on a professor to view a list of their top 10 collaborators
- Faculty Profiles:
  - Displays the top 10 collaborators of the professor, ranked by the number of collaborations
  - Click the yellow star button to favorite/unfavorite a professor

#### <u>Widget 3: Favorite Faculty (`widget3.py`)</u>
![image of widget3](<assets/widget3.png>)
**Purpose**: Personal favorite faculty management across all schools

**Key Features**:
- Real-time Updates
  - The favorite status is synced with other widgets
- Faculty Profiles
  - Shows all favorite faculty across all schools
  - Click the yellow star button to unfavorite a faculty

#### <u>Widget 4: Keyword Analytics (`widget4.py`)</u>
![image of widget4](<assets/widget4.png>)
**Purpose**: Visualize research focus areas through keyword analysis

**Key Features**:
- Multiple Analysis Types
  - Global research keyword analytics
  - School-specific research keyword analytics
- Word Cloud Visualization
  - Clear representation of the top 50 keywords in a word cloud graph
- Keyword Score Data
  - Lists the top 5 keywords with score

#### <u>Widget 5: Publication Trends (`widget5.py`)</u>
![image of widget5](<assets/widget5.png>)
**Purpose**: Analyze publication patterns over time

**Key Features**:
- Time Series Chart
  - Displays a line chart of the selected school's number of publications over time
- Additional Statistics
  - Displays the total publications, average number of publications per year, and time span

#### <u>Widget 6: Peer-School Comparison (`widget6.py`)</u>
![image of widget6](<assets/widget6.png>)
**Purpose**: Compare universities based on faculty research overlap

**Key Features**:
- Bar Chart Visualization
  - Displays the top 10 peer schools based on the number of keyword overlaps
  - School name as the x-axis and keyword overlap score as the y-axis
- Additional Statistics
  - Displays the top 10 peer schools' average score and the score range

### Reusable Components

#### <u>Faculty Card Component (`faculty_card.py`)</u>
![image of faculty card](<assets/faculty_card.png>)
**Purpose**: Standardized faculty information display across widgets

**Key Features**:
- Modular Design
  - Configurable styling for different use cases from different widgets
  - Displays the basic information fo a faculty including name, picture, position, school, research interest, contact information, etc.
  - Optional display of ranks
- Favorite feature
  - Displays a yellow button filled or empty to indicate the favorite status
  - Uses faculty id and widget id to construct component ids to sync the favorite status across different widgets while preventing conflicts


## Implementation
The **Personal Research Explorer** dashboard is a Python-based web application built with the following frameworks, libraries, and tools:

- **Dash & Plotly**  
  Used for the interactive UI and all charts (line charts, bar charts, scatter plots). Dash’s component and callback architecture drives reactive updates when the user selects a school, filters faculty, toggles favorites, or switches views.

- **Pandas**  
  For lightweight in-memory data wrangling—transforming SQL and NoSQL query results into DataFrame objects that feed directly into Plotly charts and Dash tables.

- **MySQL Connector Python**  
  Provides a direct Python driver to our local MySQL `academicworld` database. We use prepared statements, views, and stored procedures to power the Faculty Discovery, Favorite Faculty, Publication Trends, and Peer-School Comparison widgets.

- **PyMongo**  
  To connect to our local MongoDB instance for keyword analytics. We pull aggregated keyword scores from MongoDB collections and use them to generate both global and school-specific word clouds.

- **Neo4j**  
  Used to query the collaboration relationships stored in Neo4j. A parameterized Cypher query returns the top collaborators for any selected professor, which we then enrich with MySQL-driven favorite status and display as cards.

- **WordCloud & Matplotlib**  
  For rendering keyword word clouds. We generate frequency maps from MongoDB results, draw them with WordCloud, render via Matplotlib, and encode the figure as a base64 PNG for embedding in Dash.

- **Python Standard Library**  
  Modules such as `datetime` and `json` are used to handle various basic data operations.

## Database Techniques

**Techniques Implemented:**
1. Indexing
2. View
3. Stored Procedure

### Indexing
- Five critical indexes are automatically created in MySQL at application startup.
  - `idx_faculty_name` on `faculty(name)`
  - `idx_faculty_university_id` on `faculty(university_id)`
  - `idx_faculty_favorite` on `faculty(favorite)`
  - `idx_university_name` on `university(name)`
  - `idx_faculty_publication_faculty_id` on `faculty_publication(faculty_Id)`
- These indexes are chosen based on the most common and performance-critical query patterns in the application, such as searching faculty by name, filtering faculty by school, finding favorite faculty, and retrieving publication trends. Indexing these columns significantly improves query speed and overall dashboard responsiveness.
- Code Snippet:
  ```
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
  ```

### View
- The application creates and uses a MySQL view called `pubs_by_year_per_school`, which aggregates publication counts by year and university, and is defined at startup if it does not already exist.
- The view allows for efficient retrieval of publication trends over time for each school, reducing the complexity and cost of repeated aggregation queries. It is used in the Publication Trends widget to quickly display year-by-year publication data for the selected university.
- Code Snippet
   ```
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
   ```

### Stored Procedure
- The application defines and uses a stored procedure in MySQL called `get_peer_schools_by_faculty_kw`, which is created at startup and is called from the Peer-School Comparison widget to perform a complex query that finds peer schools based on shared faculty research keywords.
- This stored procedure encapsulates a multi-join, group-by, and ranking query that would otherwise be expensive to run from the application layer. By using a stored procedure, the logic is centralized in the database for efficiency and maintainability. It also allows the application to simply call the procedure and retrieve results, improving overall clarity and performance.
- Code Snippet
  ```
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
  ```

## Extra-Credit Capabilities

### Multi-database Querying

#### What is it?
In widget 2 - Collaboration Network, when the user selects a professor, the app queries Neo4j to find their top 10 collaborators. Then for each collaborator, the app uses the faculty's id to query MySQL to fetch their favorite status, and displays all this information in a unified list of faculty cards.

#### Why?
I wanted to take advantage of Neo4j for its capability of querying complex relationships, which is suitable for widget 2 since we're looking for professors that have published the same publication. However, the favorite status data is only stored in MySQL's faculty table. Therefore, we need to do an extra query to MySQL for each collaborator after fetching them from the Neo4j database.

#### How is it non-straightforward?
The issue that I encountered was that Neo4j and MySQL use different ID formats. Neo4j nodes use string-prefixed IDs (e.g. "f12"), whereas the MySQL faculty table uses plain integer keys (e.g. 12). To join these datasets, the application must strip the Neo4j prefix and cast the remainder to an integer before issuing the MySQL lookup. This extra conversion step adds a small amount of logic and error-handling complexity to keep the two systems in sync.

#### Code snippet
```
@callback(
    Output('collaboration-network', 'children'),
    [Input('professor-selector', 'value'),
     Input('school-selector', 'value')]
)
def update_collaboration_network(selected_professor, selected_school):
    
    ...
    
    # Get collaboration data from Neo4j
    collaborations = get_collaboration_network(selected_professor)
    
    ...
    
    # Create a faculty card for each collaborator
    collaboration_cards = []
    for i, collab in enumerate(collaborations, 1):
        
        # Convert collaboration data to faculty format
        faculty_id = collab['faculty_id']
        
        # Remove 'f' prefix from Neo4j faculty ID to match MySQL IDs
        if isinstance(faculty_id, str) and faculty_id.startswith('f'):
            faculty_id = int(faculty_id[1:])

        # Query the collaborator's favorite status from MySQL
        favorite_status = get_faculty_favorite_status(faculty_id)
        
        faculty_data = {
            'id': faculty_id,
            'name': collab['faculty_name'],
            'position': collab.get('faculty_position', ''),
            'research_interest': collab.get('research_interest', ''),
            'email': collab.get('faculty_email', ''),
            'phone': collab.get('faculty_phone', ''),
            'photo_url': collab.get('faculty_photo_url', ''),
            'collaboration_count': collab['collaboration_count'],
            'institute_name': collab.get('institute_name', ''),
            'favorite': favorite_status
        }
        
        card = create_faculty_card(
            faculty=faculty_data,
            rank=i,
            widget='widget2'
        )
        collaboration_cards.append(card)
    
    return html.Div([
        html.H4(f"Top 10 Co-authors for {selected_professor}", 
               style={'color': '#2c3e50', 'marginBottom': '20px', 'textAlign': 'center'}),
        html.Div(collaboration_cards)
    ])
```

## Contributions
I, **David Wang**,  worked individually on this project and spent **approximately 60 hours** developing the entire application. This includes coming up with the application purpose, designing the user interface, implementing the database utilities and widget functionalities, and writing comprehensive documentation.
