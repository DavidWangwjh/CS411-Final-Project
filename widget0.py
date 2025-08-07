from dash import html, dcc, Input, Output, callback, ctx, ALL, no_update
from mysql_utils import get_schools, update_recently_searched, get_recently_searched_schools

def create_widget0():
    """Widget 0: School Selector and Recently Searched"""
    return html.Div([
        html.H3("School Selection", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),

        html.Div([
            html.Label("Select a School:", style={'fontWeight': 'bold', 'marginBottom': '10px', 'display': 'block'}),
            dcc.Dropdown(
                id='school-selector',
                options=get_school_options(),
                placeholder='Select a school',
                style={'width': '100%', 'minWidth': '400px'}
            ),
            html.Div(id='recently-searched-container', children='No recently searched schools', style={'marginTop': '12px'})
        ], style={'flex': '1', 'marginRight': '20px', 'justifyContent': 'center', 'alignItems': 'center', 'marginBottom': '20px'})
    ], style={'height': '100%', 'display': 'flex', 'flexDirection': 'column', 'justifyContent': 'center', 'alignItems': 'center'})

def get_school_options():
    """Get schools from MySQL database"""
    try:
        schools = get_schools()
        return [{'label': school['name'], 'value': school['name']} for school in schools]
    except Exception as e:
        print(f"Error getting schools from database: {e}")
        return []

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
        
        # Render each recent school as a clickable button
        school_buttons = []
        for i, school in enumerate(recent_schools):
            school_buttons.append(
                html.Button(
                    school['name'],
                    id={'type': 'recent-school-btn', 'index': i, 'school_name': school['name']},
                    n_clicks=0,
                    style={
                        'backgroundColor': '#ecf0f1',
                        'padding': '4px 8px',
                        'borderRadius': '4px',
                        'marginRight': '5px',
                        'fontSize': '14px',
                        'border': 'none',
                        'cursor': 'pointer',
                        'color': '#34495e'
                    }
                )
            )
        return html.Div(school_buttons), selected_school
    except Exception as e:
        print(f"Error getting recently searched schools: {e}")
        return html.Div('Error loading recent schools', style={'color': '#e74c3c', 'fontStyle': 'italic'}), selected_school

# Callback to handle clicking a recent school button
@callback(
    Output('school-selector', 'value', allow_duplicate=True),
    Input({'type': 'recent-school-btn', 'index': ALL, 'school_name': ALL}, 'n_clicks'),
    prevent_initial_call=True
)
def select_recent_school(n_clicks_list):
    triggered = ctx.triggered_id
    if not triggered:
        return no_update
    # triggered is a dict: {'type': 'recent-school-btn', 'index': i, 'school_name': name}
    return triggered['school_name'] 