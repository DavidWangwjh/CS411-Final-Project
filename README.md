# Personal Research Explorer

## Purpose
### Application Scenario
The Research Explorer is designed for graduate students, academic institutions and researchers who need to explore and analyze various data across universities. It serves as a comprehensive platform for discovering faculty profiles, uncovering collaboration opportunities, and understanding each school's research keywords and publication trends.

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
Open your browser and go to `http://localhost:8000` (or the port you specified in app.py). Once the page loads, look at the top right corner, all three databases should have a check mark next to it. If not, please make sure your databases are running and using the port specified in the corresponding utility file.

#### Widget 0 - School Selector
Use the school selector or click on the most recently searched school to select a university.

#### Widget 1 - Faculty Discovery
View a list of faculty profiles from the selected university. Expand filters to filter by name, position, and research interest. Click ☆/★ to add/remove a faculty to your favorite list.

#### Widget 2 - Collaboration Network
Select a faculty to see their top 10 collaborators and the number of collaborations. Click ☆/★ to add/remove a faculty to your favorite list.

#### Widget 3 - Favorite Faculty
View a list of your favorite faculty profiles. Click ★ to remove a faculty from your favorite list.

#### Widget4 - Keyword Analytics
View the top 50 keywords from all universities and from the selected university. This is ranked by the total keyword score of all faculty from all universities and from the selected university.

#### Widget5 - Publication Trends
View the publication trend for the selected school in a scatter plot.

#### Widget 6 - Peer-School Comparison
View the top 10 peer schools for the selected university in a bar chart.

## Design (Overall Architecture & Components)

### Main Application (`app.py`)
- Used Dash to set up the frontend layout of the application.
- Implemented global callback functions to handle global states change and initial loads.
- Displays database connection statuses

### Database Utilities
- **MySQL (`mysql_utils.py`)**: Primary relational database for querying faculty, publications, and universities
- **Neo4j (`neo4j_utils.py`)**: Graph database for querying faculty collaboration networks
- **MongoDB (`mongodb_utils.py`)**: Document database for querying and calculating keyword scores across universities

### Components Breakdown

#### Widget 0: School Selector (`widget0.py`)
![image of widget0](<assets/widget0.png>)
**Purpose**: Global school selection and convenient recently searched schools buttons

**Key Features**:
- Dropdown Selector: Scroll through the dropdown menu or enter university name to choose a university to explore
- Recently Searched
  - Displays a list of 3 most recently searched schools as clickable buttons
  - Clicking a recent school instantly updates the selection and refreshes all dependent widgets
  - Every search automatically updates the 3 most recently searched schools


#### Widget 1: Faculty Discovery (`widget1.py`)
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

#### Widget 2: Collaboration Network (`widget2.py`)
![image of widget2](<assets/widget2.png>)
**Purpose**: Explore a faculty's collaboration network

**Key Features**:
- Professor Selection
  - Dropdown menu populated with all faculty from selected school
  - Click on a professor to view a list of their top 10 collaborators
- Faculty Profiles:
  - Displays the top 10 collaborators of the professor, ranked by the number of collaborations
  - Click the yellow star button to favorite/unfavorite a professor

#### Widget 3: Favorite Faculty (`widget3.py`)
![image of widget3](<assets/widget3.png>)
**Purpose**: Personal favorite faculty management across all schools

**Key Features**:
- Real-time Updates
  - The favorite status is synced with other widgets
- Faculty Profiles
  - Shows all favorite faculty across all schools
  - Click the yellow star button to unfavorite a faculty

#### Widget 4: Keyword Analytics (`widget4.py`)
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

#### Widget 5: Publication Trends (`widget5.py`)
![image of widget5](<assets/widget5.png>)
**Purpose**: Analyze publication patterns over time

**Key Features**:
- Time Series Chart
  - Displays a line chart of the selected school's number of publications over time
- Additional Statistics
  - Displays the total publications, average number of publications per year, and time span

#### Widget 6: Peer-School Comparison (`widget6.py`)
![image of widget6](<assets/widget6.png>)
**Purpose**: Compare universities based on faculty research overlap

**Key Features**:
- Bar Chart Visualization
  - Displays the top 10 peer schools based on the number of keyword overlaps
  - School name as the x-axis and keyword overlap score as the y-axis
- Additional Statistics
  - Displays the top 10 peer schools' average score and the score range

### Reusable Components

#### Faculty Card Component (`faculty_card.py`)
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

## Database Techniques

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
