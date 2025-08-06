# Research Explorer

## Purpose
### Application Scenario
The Research Explorer is designed for graduate students, academic institutions and researchers who need to explore and analyze various data across universities. It serves as a comprehensive platform for discovering faculty profiles, understanding each school's research keywords and trends, uncovering collaboration opportunities.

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
Open your browser and go to `http://localhost:8000` (or the port you specified in app.py).

#### Widget 0 - School Selector
Use the school selector or click on the most recently searched school to select a university.

#### Widget 1 - Faculty Discovery
Explore and filter faculty from the selected university. Expand filters to filter by name, position, and research interest. Click ☆/★ to add/remove a faculty to your favorite list.

#### Widget 2 - Collaboration Network
Select a professor to see their top 10 collaborators. Click ☆/★ to add/remove a faculty to your favorite list.

#### Widget 6 - Favorite Faculty
View a list of your favorite faculty profiles. Click ★ to remove a faculty to your favorite list.

## Application Architecture

### Main Application (`app.py`)
- **Framework**: Dash web application with a 1-3-1-2 grid layout
- **Database Integration**: Connects to MySQL, Neo4j, and MongoDB databases
- **Layout**: Responsive grid with 7 widgets arranged in 4 rows (including the new school selector widget)
- **Global State Management**: School selection and recently searched schools are managed as a dedicated widget (`widget0.py`)
- **Global Callbacks**: Manages favorite faculty toggling across all widgets with real-time synchronization
- **Performance Optimization**: Automatic MySQL index creation at startup for optimal query performance

### Database Layer
- **MySQL (`mysql_utils.py`)**: Primary relational database for faculty, publications, and universities
- **Neo4j (`neo4j_utils.py`)**: Graph database for collaboration networks and relationships
- **MongoDB (`mongodb_utils.py`)**: Document database for keyword analytics and faculty keyword data
- **Connection Management**: Separate connection functions for each database
- **Data Views**: Pre-created views for publication trends
- **Stored Procedures**: MySQL stored procedures for complex peer school analysis
- **Performance Indexes**: Strategic MySQL indexes for frequently queried columns

## Widget-by-Widget Breakdown

### Widget 0: School Selector & Recently Searched
**Purpose**: Centralized school selection and quick access to recently searched schools

**Key Features**:
- Dropdown Selector: Choose a university to drive all downstream analytics
- Recently Searched: Displays a list of recently selected schools as clickable buttons
- Rapid Navigation: Clicking a recent school instantly updates the selection and refreshes all dependent widgets
- Widget Styling: Consistent appearance with other widgets (background, border radius, shadow)
- Pattern-Matching Callbacks: Uses Dash pattern-matching for dynamic button creation and handling

### Widget 1: Faculty Discovery
**Purpose**: Interactive faculty exploration with filtering capabilities

**Key Features**:
- Collapsible Filters: Toggle button to show/hide advanced filtering options
- Multi-criteria Filtering: Name, position, and research interest filters
- Real-time Search: Dynamic filtering as users type
- Faculty Cards: Reusable component displaying comprehensive faculty information
- Favorite System: Yellow star button to mark/unmark faculty as favorites
- Conditional Display: Hides empty faculty attributes for cleaner presentation
- Photo Integration: Displays faculty photos when available

### Widget 2: Collaboration Network
**Purpose**: Analyze faculty collaboration patterns using graph database

**Key Features**:
- Professor Selection: Dropdown populated with faculty from selected school
- Top 10 Co-authors: Ranked list of most frequent collaborators
- Collaboration Metrics: Number of joint publications for each co-author
- Cross-institutional Data: Shows collaborators from any university
- Rich Faculty Cards: Displays photo, position, institute, collaboration count
- ID Conversion: Handles Neo4j faculty ID prefix conversion (f12 → 12)
- Favorite Integration: Yellow stars for favoriting collaborators

### Widget 3: Keyword Analytics
**Purpose**: Visualize research focus areas through keyword analysis using MongoDB

**Key Features**:
- Multiple Analysis Types: School-specific, global, and faculty-by-keyword analysis
- Word Cloud Visualization: Dynamic keyword cloud using matplotlib
- MongoDB Integration: Uses embedded keyword data with scores
- Advanced Filtering: Search faculty by specific keywords
- Rich Statistics: Keyword scores, faculty counts, and university distribution
- Faculty Search: Horizontal scrolling list of faculty by keyword
- Cross-Database Integration: Combines MongoDB keyword data with MySQL faculty data

### Widget 4: Publication Trends
**Purpose**: Analyze publication patterns over time

**Key Features**:
- Time Series Chart: Interactive Plotly line chart
- Publication Counts: Year-by-year publication statistics
- Summary Statistics: Total publications, averages, time span
- Responsive Design: Adapts to different screen sizes
- Professional Styling: Clean, academic-focused design
- MySQL View Integration: Uses pre-computed `pubs_by_year_per_school` view

### Widget 5: Peer-School Comparison
**Purpose**: Compare universities based on faculty research overlap

**Key Features**:
- Faculty Keyword Analysis: Compares research interests across schools
- Bar Chart Visualization: Interactive Plotly bar chart
- Scoring System: Quantifies research overlap between institutions
- Top Peer Schools: Ranked list of most similar institutions
- Stored Procedures: Uses MySQL procedures for complex analysis

### Widget 6: Favorite Faculty
**Purpose**: Global favorite faculty management across all schools

**Key Features**:
- Global View: Shows all favorite faculty regardless of school
- Cross-school Favorites: Displays favorites from any university
- Unfavorite Capability: Remove faculty from favorites list
- Real-time Updates: Syncs with other widgets
- Persistent Storage: Database-backed favorite system
- Yellow Stars: Consistent favorite star styling across all widgets

## Reusable Components

### Faculty Card Component (`faculty_card.py`)
**Purpose**: Standardized faculty information display across widgets

**Key Features**:
- Modular Design: Configurable for different use cases
- Widget-specific IDs: Unique button IDs to prevent conflicts
- Conditional Display: Shows/hides fields based on data availability
- Flexible Styling: Customizable appearance
- Favorite Integration: Built-in yellow star button functionality
- Ranking Support: Optional rank badge for collaboration networks
- Photo Integration: Responsive faculty photo display
- Cross-Database Compatibility: Handles data from MySQL, Neo4j, and MongoDB

## Database Integration

### MySQL Database
- Faculty and university information
- Publication data and trends
- Peer school analysis
- Favorite faculty management
- School selection and recently searched tracking

**Key Tables**:
- `faculty`: Core faculty information with favorite status
- `university`: Institution data with recently_searched tracking
- `publication`: Research publications
- `keyword`: Research keywords and topics
- `faculty_publication`: Many-to-many relationships
- `publication_keyword`: Publication-keyword associations

**Views and Procedures**:
- `pubs_by_year_per_school`: Publication trends view
- `get_peer_schools_by_faculty_kw`: Stored procedure for peer analysis

**Performance Optimizations**:
- 5 critical indexes for frequently queried columns:
  - `idx_faculty_university_id`: Faculty filtering by school
  - `idx_university_name`: School lookups and selection
  - `idx_faculty_publication_faculty_id`: Publication trends and collaboration
  - `idx_faculty_name`: Faculty name searches and filtering
  - `idx_faculty_favorite`: Favorite faculty functionality

### MongoDB Database
- Keyword analytics and research focus analysis
- Faculty keyword specialization tracking
- Rich document-based faculty data
- Advanced aggregation and analysis

**Key Collections**:
- `faculty`: Faculty documents with embedded keywords and affiliation data
- `publications`: Publication documents with metadata

### Neo4j Database
- Collaboration network analysis
- Faculty relationship mapping
- Cross-institutional connections

**Key Nodes and Relationships**:
- `FACULTY` nodes with properties
- `PUBLICATION` nodes
- `INSTITUTE` nodes
- `PUBLISH` relationships
- `AFFILIATION_WITH` relationships

**Data Integration**:
- Faculty ID conversion (f12 → 12) for cross-database compatibility
- Institute affiliation data for collaboration context

## Database Techniques Used

**Techniques Implemented:**
- Indexing
- View
- Stored Procedure

### Indexing
**How:**
- Five critical indexes are automatically created in MySQL at application startup. These are:
  - `idx_faculty_university_id` on `faculty(university_id)`
  - `idx_university_name` on `university(name)`
  - `idx_faculty_publication_faculty_id` on `faculty_publication(faculty_Id)`
  - `idx_faculty_name` on `faculty(name)`
  - `idx_faculty_favorite` on `faculty(favorite)`

**Why:**
- These indexes are chosen based on the most common and performance-critical query patterns in the application, such as filtering faculty by school, searching by name, retrieving publication trends, and quickly finding favorite faculty. Indexing these columns significantly improves query speed and overall dashboard responsiveness.

### View
**How:**
- The application creates and uses a MySQL view called `pubs_by_year_per_school`.
- This view aggregates publication counts by year and university, and is defined at startup if it does not already exist.

**Why:**
- The view allows for efficient retrieval of publication trends over time for each school, reducing the complexity and cost of repeated aggregation queries. It is used in the Publication Trends widget to quickly display year-by-year publication data for the selected university.

### Stored Procedure
**How:**
- The application defines and uses a stored procedure in MySQL called `get_peer_schools_by_faculty_kw`.
- This procedure is created at startup and is called from the Peer-School Comparison widget to perform a complex query that finds peer schools based on shared faculty research keywords.

**Why:**
- The stored procedure encapsulates a multi-join, group-by, and ranking query that would otherwise be expensive and error-prone to run from the application layer. By using a stored procedure, the logic is centralized in the database for efficiency, maintainability, and security. It also allows the application to simply call the procedure and retrieve results, improving code clarity and performance.

## Extra-Credit Capabilities

### Multi-database Querying: Features That Require Cross-Database Integration

**1. Collaboration Network (Widget 2)**  
**What is it?**  
When a user selects a professor (from MySQL), the app queries Neo4j to find the top 10 co-authors (collaborators) for that professor. For each co-author, the app then queries MySQL to fetch their favorite status and school affiliation, and displays all this information in a unified list of faculty cards.

**Why is it useful/cool?**  
This lets users explore real academic collaboration networks, not just static lists. They can see which collaborators are from which schools, and instantly favorite/unfavorite them, with all widgets updating in real time.

**How is it non-straightforward?**  
- Neo4j and MySQL use different ID formats, so the app must convert IDs (e.g., 'f12' → 12).
- For each Neo4j result, the app must do a secondary lookup in MySQL for favorite status and school.
- Favoriting a co-author updates MySQL, but the UI must refresh both the Neo4j-driven network and the MySQL-driven favorite list.
- The system must handle cases where a co-author exists in one database but not the other.

**How is it built?**  
- The `update_collaboration_network` function in `widget2.py` orchestrates the process: it queries Neo4j, converts IDs, queries MySQL for each co-author, and merges the results for display.

---

**2. Keyword Analytics (Widget 3)**  
**What is it?**  
When a user searches for faculty by keyword, the app queries MongoDB to find faculty with that keyword, then for each faculty, queries MySQL to get their favorite status and school affiliation. The results are displayed as a horizontal, scrollable list of faculty cards.

**Why is it useful/cool?**  
This enables users to discover faculty experts in a research area, regardless of school, and see their favorite status and school info in one place—even though the keyword data comes from MongoDB and the favorite/school data comes from MySQL.

**How is it non-straightforward?**  
- MongoDB and MySQL use different schemas and may have different sets of faculty.
- For each MongoDB result, the app must do a secondary lookup in MySQL for favorite status and school.
- Favoriting a faculty member updates MySQL, but the UI must refresh both the MongoDB-driven keyword list and the MySQL-driven favorite list.

**How is it built?**  
- The `update_keyword_analytics` function in `widget3.py` handles this: it queries MongoDB for faculty by keyword, then for each, queries MySQL for favorite status and school, and merges the results for display.

---

**3. Global Favorite System (All Widgets)**  
**What is it?**  
Favoriting or unfavoriting a faculty member in any widget (regardless of whether the data comes from MySQL, Neo4j, or MongoDB) updates the favorite status in MySQL and triggers a global callback that refreshes all widgets to reflect the change.

**Why is it useful/cool?**  
This ensures a consistent, real-time user experience: no matter where you favorite a faculty member, the change is instantly reflected everywhere, even if the faculty data originated from a different database.

**How is it non-straightforward?**  
- The favorite button may appear in a widget driven by Neo4j or MongoDB, but the favorite status is stored in MySQL.
- The global callback must update all widgets, regardless of their data source, to keep the UI in sync.

**How is it built?**  
- The global callback in `app.py` listens for favorite button clicks from all widgets, updates MySQL, and then calls the update functions for all widgets to refresh their content.

---

**Summary:**  
These features demonstrate true multi-database querying, where the application must coordinate, merge, and synchronize data from MySQL, Neo4j, and MongoDB to provide a seamless, interactive user experience. This is non-trivial and goes well beyond simple single-database dashboards.

## Contributions
I'm working individually on this project and spent approximately 50-60 hours developing the Research Explorer application. This includes designing the multi-database architecture, implementing all widgets and features, creating the database utilities, developing the reusable components, and writing comprehensive documentation.
