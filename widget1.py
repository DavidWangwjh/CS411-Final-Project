from dash import html, dcc, Input, Output, callback
from mysql_utils import get_faculty_by_university, get_faculty_positions_by_university

def create_widget1():
    """Widget 1: Faculty Explorer"""
    return html.Div([
        html.H3("Faculty Explorer", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        
        # Filter controls
        html.Div([
            # Name filter
            html.Div([
                html.Label("Filter by Name:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                dcc.Input(
                    id='faculty-name-filter',
                    type='text',
                    placeholder='Enter faculty name...',
                    style={'width': '97%', 'padding': '8px', 'border': '1px solid #ddd', 'borderRadius': '4px'}
                )
            ], style={'marginBottom': '15px'}),
            
            # Position filter
            html.Div([
                html.Label("Filter by Position:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                dcc.Dropdown(
                    id='faculty-position-filter',
                    options=[{'label': 'All Positions', 'value': ''}],
                    value='',
                    placeholder='Select position...',
                    style={'width': '100%'}
                )
            ], style={'marginBottom': '15px'}),
            
            # Research interest filter
            html.Div([
                html.Label("Filter by Research Interest:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                dcc.Input(
                    id='faculty-research-filter',
                    type='text',
                    placeholder='Enter research interest...',
                    style={'width': '97%', 'padding': '8px', 'border': '1px solid #ddd', 'borderRadius': '4px'}
                )
            ], style={'marginBottom': '15px'}),
            
            # Clear filters button
            html.Button(
                'Clear Filters',
                id='clear-faculty-filters',
                style={
                    'backgroundColor': '#e74c3c',
                    'color': 'white',
                    'border': 'none',
                    'padding': '8px 16px',
                    'borderRadius': '4px',
                    'cursor': 'pointer',
                    'width': '100%'
                }
            )
        ], style={'marginBottom': '20px', 'padding': '15px', 'backgroundColor': '#f8f9fa', 'borderRadius': '8px'}),
        
        # Faculty list container
        html.Div(id='faculty-list-container', style={'maxHeight': '400px', 'overflowY': 'auto'})
    ])

@callback(
    Output('faculty-list-container', 'children'),
    [Input('faculty-name-filter', 'value'),
     Input('faculty-position-filter', 'value'),
     Input('faculty-research-filter', 'value'),
     Input('clear-faculty-filters', 'n_clicks'),
     Input('school-selector', 'value')]
)
def update_faculty_list(name_filter, position_filter, research_filter, clear_clicks, selected_school):
    """Update faculty list based on filters and selected school"""
    if not selected_school:
        return html.Div(
            "Please select a school to view faculty.",
            style={'textAlign': 'center', 'color': '#7f8c8d', 'fontStyle': 'italic', 'padding': '20px'}
        )
    
    # Get faculty data with filters
    faculty_list = get_faculty_by_university(
        university_name=selected_school,
        name_filter=name_filter if name_filter else None,
        position_filter=position_filter if position_filter else None,
        research_filter=research_filter if research_filter else None
    )
    
    if not faculty_list:
        return html.Div(
            "No faculty found matching the criteria.",
            style={'textAlign': 'center', 'color': '#7f8c8d', 'fontStyle': 'italic', 'padding': '20px'}
        )
    
    # Create faculty cards
    faculty_cards = []
    for faculty in faculty_list:
        # Build card content dynamically based on available data
        card_content = []
        
        # Always show name
        card_content.append(html.H4(faculty['name'], style={'color': '#2c3e50', 'marginBottom': '8px', 'fontSize': '16px'}))
        
        # Add faculty photo if available
        if faculty.get('photo_url') and faculty['photo_url'].strip():
            card_content.append(html.Img(
                src=faculty['photo_url'],
                style={
                    'width': '100px',
                    'height': '100px',
                    'borderRadius': '50%',
                    'objectFit': 'cover',
                    'marginBottom': '5px',
                    'border': '2px solid #e0e0e0'
                },
                alt=f"Photo of {faculty['name']}"
            ))
        
        # Conditionally add other attributes if they have values
        if faculty.get('position') and faculty['position'].strip():
            card_content.append(html.P(f"Position: {faculty['position']}", style={'color': '#34495e', 'marginBottom': '5px', 'fontSize': '14px'}))
        
        if faculty.get('research_interest') and faculty['research_interest'].strip():
            card_content.append(html.P(f"Research: {faculty['research_interest']}", style={'color': '#7f8c8d', 'marginBottom': '5px', 'fontSize': '14px'}))
        
        if faculty.get('email') and faculty['email'].strip():
            card_content.append(html.P(f"Email: {faculty['email']}", style={'color': '#7f8c8d', 'marginBottom': '5px', 'fontSize': '14px'}))
        
        if faculty.get('phone') and faculty['phone'].strip():
            # Set marginBottom to 0 for the last element
            card_content.append(html.P(f"Phone: {faculty['phone']}", style={'color': '#7f8c8d', 'marginBottom': '0px', 'fontSize': '14px'}))
        
        card = html.Div(card_content, style={
            'backgroundColor': 'white',
            'padding': '15px',
            'marginBottom': '10px',
            'borderRadius': '8px',
            'border': '1px solid #e0e0e0',
            'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
            'textAlign': 'center'
        })
        faculty_cards.append(card)
    
    return html.Div(faculty_cards)

@callback(
    [Output('faculty-name-filter', 'value'),
     Output('faculty-position-filter', 'value'),
     Output('faculty-research-filter', 'value')],
    Input('clear-faculty-filters', 'n_clicks')
)
def clear_faculty_filters(n_clicks):
    """Clear all faculty filters"""
    if n_clicks:
        return '', '', ''
    return None, None, None

@callback(
    Output('faculty-position-filter', 'options'),
    Input('school-selector', 'value')
)
def update_position_options(selected_school):
    """Update position dropdown options based on selected school"""
    if not selected_school:
        return [{'label': 'All Positions', 'value': ''}]
    
    positions = get_faculty_positions_by_university(selected_school)
    return [{'label': 'All Positions', 'value': ''}] + [{'label': pos, 'value': pos} for pos in positions]
