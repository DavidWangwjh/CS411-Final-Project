from dash import Dash, html, dcc, Input, Output, callback, State, callback_context, no_update, ALL
from mysql_utils import create_publication_trends_view, create_peer_school_procedures, create_mysql_indexes, create_favorite_column, toggle_faculty_favorite, test_connection as test_mysql_connection
from neo4j_utils import test_connection as test_neo4j_connection
from mongodb_utils import test_connection as test_mongodb_connection
from widget0 import create_widget0
from widget1 import create_widget1
from widget2 import create_widget2
from widget3 import create_widget3
from widget4 import create_widget4
from widget5 import create_widget5
from widget6 import create_widget6
import json

app = Dash(__name__, suppress_callback_exceptions=True, title="Personal Research Explorer Portal")

# Additional set up
create_favorite_column()
create_mysql_indexes()
create_publication_trends_view()
create_peer_school_procedures()

app.layout = html.Div([
    html.H1("Personal Research Explorer Portal", style={'textAlign': 'center', 'color': '#2c3e50', 'marginBottom': '30px'}),
    
    # Database connection status
    html.Div([
        html.P(f"MySQL {'✅' if test_mysql_connection() else '❌'}", 
               style={'textAlign': 'center', 'color': '#27ae60' if test_mysql_connection() else '#e74c3c', 'marginBottom': '5px'}),
        html.P(f"Neo4j {'✅' if test_neo4j_connection() else '❌'}", 
               style={'textAlign': 'center', 'color': '#27ae60' if test_neo4j_connection() else '#e74c3c', 'marginBottom': '5px'}),
        html.P(f"MongoDB {'✅' if test_mongodb_connection() else '❌'}", 
               style={'textAlign': 'center', 'color': '#27ae60' if test_mongodb_connection() else '#e74c3c', 'marginBottom': '10px'})
    ], style={'position': 'absolute', 'top': '-5px', 'right': '20px', 'display': 'flex', 'gap': '10px'}),
    
    # Widgets grid - 1-3-1-2 layout
    html.Div([
        # Widget 0 - School Selector and Recently Searched
        html.Div(create_widget0(), style={
            'padding': '15px', 
            'backgroundColor': '#f8f9fa', 
            'borderRadius': '8px', 
            'boxShadow': '1px 2px 4px rgba(0,0,0,0.5)',
            'marginBottom': '20px'
        }),
        # Row 1 - 3 widgets with max height
        html.Div([
            html.Div(create_widget1(), style={
                'padding': '15px', 
                'backgroundColor': '#f8f9fa', 
                'borderRadius': '8px', 
                'boxShadow': '1px 2px 4px rgba(0,0,0,0.5)',
                'height': '700px',
                'display': 'flex',
                'flexDirection': 'column'
            }),
            html.Div(create_widget2(), style={
                'padding': '15px', 
                'backgroundColor': '#f8f9fa', 
                'borderRadius': '8px', 
                'boxShadow': '1px 2px 4px rgba(0,0,0,0.5)',
                'height': '700px',
                'display': 'flex',
                'flexDirection': 'column'
            }),
            html.Div(create_widget6(), style={
                'padding': '15px', 
                'backgroundColor': '#f8f9fa', 
                'borderRadius': '8px', 
                'boxShadow': '1px 2px 4px rgba(0,0,0,0.5)',
                'height': '700px',
                'display': 'flex',
                'flexDirection': 'column'
            })
        ], style={'display': 'grid', 'gridTemplateColumns': 'repeat(3, 1fr)', 'gap': '20px', 'marginBottom': '20px'}),
        
        # Row 2 - 1 widget (centered)
        html.Div([
            html.Div(create_widget3(), style={'padding': '15px', 'backgroundColor': '#f8f9fa', 'borderRadius': '8px', 'boxShadow': '1px 2px 4px rgba(0,0,0,0.5)', 'width': '98%', 'margin': '0 auto'})
        ], style={'marginBottom': '20px'}),
        
        # Row 3 - 2 widgets
        html.Div([
            html.Div(create_widget4(), style={'padding': '15px', 'backgroundColor': '#f8f9fa', 'borderRadius': '8px', 'boxShadow': '1px 2px 4px rgba(0,0,0,0.5)'}),
            html.Div(create_widget5(), style={'padding': '15px', 'backgroundColor': '#f8f9fa', 'borderRadius': '8px', 'boxShadow': '1px 2px 4px rgba(0,0,0,0.5)'})
        ], style={'display': 'grid', 'gridTemplateColumns': 'repeat(2, 1fr)', 'gap': '20px'})
    ], style={'padding': '20px'})
], style={'position': 'relative', 'margin-top': '50px'})



@callback(
    [Output('faculty-list-container', 'children', allow_duplicate=True),
     Output('favorite-faculty-container', 'children', allow_duplicate=True),
     Output('collaboration-network', 'children', allow_duplicate=True),
     Output('faculty-by-keyword', 'children', allow_duplicate=True)],
    [Input({'type': 'fav-btn', 'faculty_id': ALL, 'widget': 'widget1'}, 'n_clicks'),
     Input({'type': 'fav-btn', 'faculty_id': ALL, 'widget': 'widget6'}, 'n_clicks'),
     Input({'type': 'fav-btn', 'faculty_id': ALL, 'widget': 'widget2'}, 'n_clicks'),
     Input({'type': 'fav-btn', 'faculty_id': ALL, 'widget': 'widget3'}, 'n_clicks')],
    [State('school-selector', 'value'),
     State('faculty-name-filter', 'value'),
     State('faculty-position-filter', 'value'),
     State('faculty-research-filter', 'value'),
     State('professor-selector', 'value'),
     State('keyword-analysis-type', 'value'),
     State('keyword-input', 'value')],
    prevent_initial_call=True
)
def handle_global_favorite_toggle(widget1_clicks, widget6_clicks, widget2_clicks, widget3_clicks, selected_school,
                                 name_filter, position_filter, research_filter, selected_professor,
                                 analysis_type, keyword_input):
    """Global favorite toggle that updates all widgets"""
    ctx = callback_context
    if not ctx.triggered:
        return no_update, no_update, no_update, no_update
    
    # Check if any button was actually clicked
    if not any(widget1_clicks or []) and not any(widget6_clicks or []) and not any(widget2_clicks or []) and not any(widget3_clicks or []):
        return no_update, no_update, no_update, no_update
    
    # Identify which button was clicked
    triggered = ctx.triggered[0]['prop_id'].split('.')[0]
    btn_props = json.loads(triggered)
    faculty_id = btn_props['faculty_id']
    widget = btn_props['widget']
        
    # Toggle in the database
    toggle_faculty_favorite(faculty_id=faculty_id)
    
    # Import the functions from the widgets
    from widget1 import update_faculty_list
    from widget6 import update_favorite_faculty_list
    from widget2 import update_collaboration_network
    from widget3 import update_keyword_analytics
    
    # Update widget1
    if selected_school:
        widget1_content = update_faculty_list(name_filter, position_filter,
                                            research_filter, selected_school)
    else:
        widget1_content = html.Div(
            "Please select a school to view faculty.",
            style={'textAlign': 'center', 'color': '#7f8c8d', 'fontStyle': 'italic', 'padding': '20px'}
        )
    
    # Update widget6
    widget6_content = update_favorite_faculty_list()
    
    # Update widget2 (collaboration network)
    widget2_content = update_collaboration_network(selected_professor, selected_school)
    
    # Update widget3 (faculty by keyword)
    # Only update the faculty-by-keyword output, not the whole widget
    _, _, _, widget3_faculty_content = update_keyword_analytics(selected_school, analysis_type, keyword_input)
    
    # Return all outputs
    return widget1_content, widget6_content, widget2_content, widget3_faculty_content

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
