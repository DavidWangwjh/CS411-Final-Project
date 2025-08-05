from dash import Dash, html, dcc, Input, Output, callback, State, callback_context, no_update, ALL
from mysql_utils import get_schools, update_recently_searched, get_recently_searched_schools, create_publication_trends_view, create_peer_school_procedures, ensure_favorite_column_exists, toggle_faculty_favorite, test_connection
from neo4j_utils import test_connection as test_neo4j_connection
from widget1 import create_widget1
from widget2 import create_widget2
from widget3 import create_widget3
from widget4 import create_widget4
from widget5 import create_widget5
from widget6 import create_widget6
import json

app = Dash(__name__, suppress_callback_exceptions=True)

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

# Create publication trends view and peer school procedures
create_publication_trends_view()
create_peer_school_procedures()
ensure_favorite_column_exists()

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
    
    # Widgets grid - 3-1-2 layout
    html.Div([
        # Row 1 - 3 widgets with max height
        html.Div([
            html.Div(create_widget1(), style={
                'padding': '15px', 
                'backgroundColor': 'white', 
                'borderRadius': '8px', 
                'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
                'height': '500px',
                'display': 'flex',
                'flexDirection': 'column'
            }),
            html.Div(create_widget6(), style={
                'padding': '15px', 
                'backgroundColor': 'white', 
                'borderRadius': '8px', 
                'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
                'height': '500px',
                'display': 'flex',
                'flexDirection': 'column'
            }),
            html.Div(create_widget2(), style={
                'padding': '15px', 
                'backgroundColor': 'white', 
                'borderRadius': '8px', 
                'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
                'height': '500px',
                'display': 'flex',
                'flexDirection': 'column'
            })
        ], style={'display': 'grid', 'gridTemplateColumns': 'repeat(3, 1fr)', 'gap': '20px', 'marginBottom': '20px'}),
        
        # Row 2 - 1 widget (centered)
        html.Div([
            html.Div(create_widget3(), style={'padding': '15px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'width': '100%', 'margin': '0 auto'})
        ], style={'marginBottom': '20px'}),
        
        # Row 3 - 2 widgets
        html.Div([
            html.Div(create_widget4(), style={'padding': '15px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
            html.Div(create_widget5(), style={'padding': '15px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], style={'display': 'grid', 'gridTemplateColumns': 'repeat(2, 1fr)', 'gap': '20px'})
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
                    'backgroundColor': '#ecf0f1',
                    'padding': '4px 8px',
                    'borderRadius': '4px',
                    'marginRight': '5px',
                    'fontSize': '12px'
                }
            )
            school_texts.append(school_text)
        
        return html.Div(school_texts), selected_school
    except Exception as e:
        print(f"Error getting recently searched schools: {e}")
        return html.Div('Error loading recent schools', style={'color': '#e74c3c', 'fontStyle': 'italic'}), selected_school

@callback(
    [Output('faculty-list-container', 'children', allow_duplicate=True),
     Output('favorite-faculty-container', 'children', allow_duplicate=True)],
    [Input({'type': 'fav-btn', 'faculty_id': ALL, 'widget': 'widget1'}, 'n_clicks'),
     Input({'type': 'fav-btn', 'faculty_id': ALL, 'widget': 'widget6'}, 'n_clicks')],
    [State('school-selector', 'value'),
     State('faculty-name-filter', 'value'),
     State('faculty-position-filter', 'value'),
     State('faculty-research-filter', 'value')],
    prevent_initial_call=True
)
def handle_global_favorite_toggle(widget1_clicks, widget6_clicks, selected_school,
                                 name_filter, position_filter, research_filter):
    """Global favorite toggle that updates both widgets"""
    ctx = callback_context
    if not ctx.triggered:
        return no_update, no_update
    
    # Check if any button was actually clicked
    if not any(widget1_clicks or []) and not any(widget6_clicks or []):
        return no_update, no_update
    
    # Identify which button was clicked
    triggered = ctx.triggered[0]['prop_id'].split('.')[0]
    btn_props = json.loads(triggered)
    faculty_id = btn_props['faculty_id']
    widget = btn_props['widget']
    
    print(f"Global favorite toggle - faculty_id: {faculty_id}, widget: {widget}")
    
    # Toggle in the database
    toggle_faculty_favorite(faculty_id=faculty_id)
    
    # Import the functions from the widgets
    from widget1 import update_faculty_list
    from widget6 import update_favorite_faculty_list
    
    # Update both widgets
    if selected_school:
        widget1_content = update_faculty_list(name_filter, position_filter,
                                            research_filter, selected_school)
    else:
        widget1_content = html.Div(
            "Please select a school to view faculty.",
            style={'textAlign': 'center', 'color': '#7f8c8d', 'fontStyle': 'italic', 'padding': '20px'}
        )
    
    widget6_content = update_favorite_faculty_list()
    
    # Return both outputs as a tuple
    return widget1_content, widget6_content

@callback(
    Output('favorite-faculty-container', 'children'),
    Input('school-selector', 'value')
)
def initial_load_widget6(selected_school):
    """Initial load of widget6 - shows all favorites regardless of school"""
    from widget6 import update_favorite_faculty_list
    return update_favorite_faculty_list()

if __name__ == '__main__':
    app.run(port=8000,debug=True)
