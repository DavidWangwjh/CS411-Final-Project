from dash import Dash, html, dcc, Input, Output, callback

# Import all widgets
from widget1 import create_widget1
from widget2 import create_widget2
from widget3 import create_widget3
from widget4 import create_widget4
from widget5 import create_widget5
from widget6 import create_widget6

# Import MySQL utilities
from mysql_utils import get_schools, get_recently_searched_schools, update_recently_searched, test_connection, create_publication_trends_view

# Import Neo4j utilities
from neo4j_utils import test_connection as test_neo4j_connection

app = Dash()

# Get schools from database
def get_schools_from_db():
    """Get schools from MySQL database"""
    try:
        schools = get_schools()
        return [{'label': school['name'], 'value': school['name']} for school in schools]
    except Exception as e:
        print(f"Error getting schools from database: {e}")
        return []

# Get school options (database or fallback)
school_options = get_schools_from_db()

# Create publication trends view
create_publication_trends_view()

app.layout = html.Div([
    html.H1("Research Explorer", style={'textAlign': 'center', 'color': '#2c3e50', 'marginBottom': '30px'}),
    
    # Database connection status
    html.Div([
        html.P(f"MySQL Status: {'Connected' if test_connection() else 'Not Connected'}", 
               style={'textAlign': 'center', 'color': '#27ae60' if test_connection() else '#e74c3c', 'marginBottom': '5px'}),
        html.P(f"Neo4j Status: {'Connected' if test_neo4j_connection() else 'Not Connected'}", 
               style={'textAlign': 'center', 'color': '#27ae60' if test_neo4j_connection() else '#e74c3c', 'marginBottom': '10px'})
    ]),
    
    # School selector and recently searched
    html.Div([
        # Left side - School selector
        html.Div([
            html.Label("Select a School:", style={'fontWeight': 'bold', 'marginBottom': '10px', 'display': 'block'}),
            dcc.Dropdown(
                id='school-selector',
                options=school_options,
                placeholder='Select a school',
                style={'width': '300px'}
            )
        ]),
        
        # Right side - Recently searched schools
        html.Div([
            html.Label("Recently Searched:", style={'fontWeight': 'bold', 'marginBottom': '10px', 'display': 'block'}),
            html.Div(id='recently-searched-container', children='No recently searched schools')
        ], style={'marginLeft': '20px'})
    ], style={'display': 'flex', 'padding': '20px', 'marginBottom': '20px'}),
    
    # Widgets grid - 2, 1, 3 layout
    html.Div([
        # Row 1: 2 widgets
        html.Div([
            html.Div(create_widget1(), style={'padding': '15px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
            html.Div(create_widget2(), style={'padding': '15px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], style={'display': 'grid', 'gridTemplateColumns': 'repeat(2, 1fr)', 'gap': '20px', 'marginBottom': '20px'}),
        
        # Row 2: 1 widget centered
        html.Div([
            html.Div(create_widget3(), style={
                'padding': '15px',
                'backgroundColor': 'white',
                'borderRadius': '8px',
                'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
                'width': '100%',
                'margin': '0 auto'
            })
        ], style={'display': 'flex', 'justifyContent': 'center', 'marginBottom': '20px'}),
        
        # Row 3: 3 widgets
        html.Div([
            html.Div(create_widget4(), style={'padding': '15px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
            html.Div(create_widget5(), style={'padding': '15px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
            html.Div(create_widget6(), style={'padding': '15px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], style={'display': 'grid', 'gridTemplateColumns': 'repeat(3, 1fr)', 'gap': '20px'})
    ], style={'padding': '20px'})
])

@callback(
    [Output('recently-searched-container', 'children'),
     Output('school-selector', 'value')],
    Input('school-selector', 'value')
)
def handle_school_selection(selected_school):
    """Handle school selection and update recently searched"""
    if selected_school:
        try:
            # Update the recently searched for this school
            update_recently_searched(selected_school)
        except Exception as e:
            print(f"Error updating recently searched: {e}")
    
    # Update the recently searched display
    try:
        recent_schools = get_recently_searched_schools()
        
        if not recent_schools:
            return html.Div('No recently searched schools', style={'color': '#7f8c8d', 'fontStyle': 'italic'}), selected_school
        
        # Create simple text display for recent schools
        school_texts = []
        for i, school in enumerate(recent_schools):
            school_text = html.Span(
                school['name'],
                style={
                    'display': 'block',
                    'margin': '2px 0',
                    'color': '#34495e',
                    'fontSize': '14px'
                }
            )
            school_texts.append(school_text)
        
        return html.Div(school_texts), selected_school
        
    except Exception as e:
        print(f"Error updating recently searched display: {e}")
        return html.Div('Error loading recently searched schools', style={'color': 'red'}), selected_school

if __name__ == '__main__':
    app.run(port=8002,debug=True)
