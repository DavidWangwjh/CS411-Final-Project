from dash import html, dcc, Input, Output, callback
from neo4j_utils import get_collaboration_network, get_faculty_names_by_school
from mysql_utils import get_faculty_favorite_status
from faculty_card import create_faculty_card

def create_widget2():
    """Widget 2: Faculty Collaboration"""
    return html.Div([
        html.H3("Collaboration Network", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        
        # Professor selection
        html.Div([
            html.Label("Select a Professor:", style={'fontWeight': 'bold', 'marginBottom': '10px', 'display': 'block'}),
            dcc.Dropdown(
                id='professor-selector',
                options=[],
                placeholder='Select a professor...',
                style={'width': '100%', 'marginBottom': '15px'}
            )
        ]),
        
        # Collaboration network display - now flex with auto overflow
        html.Div(id='collaboration-network', style={
            'flex': '1',
            'overflowY': 'auto',
            'minHeight': '0'
        })
    ], style={'height': '100%', 'display': 'flex', 'flexDirection': 'column'})

@callback(
    Output('professor-selector', 'options'),
    Input('school-selector', 'value')
)
def update_professor_options(selected_school):
    """Update professor dropdown options based on selected school"""
    if not selected_school:
        return []
    
    faculty_names = get_faculty_names_by_school(selected_school)
    return [{'label': name, 'value': name} for name in faculty_names]

@callback(
    Output('collaboration-network', 'children'),
    [Input('professor-selector', 'value'),
     Input('school-selector', 'value')]
)
def update_collaboration_network(selected_professor, selected_school):
    """Update collaboration network based on selected professor"""
    if not selected_school:
        return html.Div(
            "Please select a school to view collaboration network.",
            style={'textAlign': 'center', 'color': '#7f8c8d', 'fontStyle': 'italic', 'padding': '20px'}
        )
    if not selected_professor:
        return html.Div(
            "Please select a professor to view their collaboration network.",
            style={'textAlign': 'center', 'color': '#7f8c8d', 'fontStyle': 'italic', 'padding': '20px'}
        )
    
    # Get collaboration data
    collaborations = get_collaboration_network(selected_professor)
    
    if not collaborations:
        return html.Div([
            html.H4(f"No collaborations found for {selected_professor}", 
                   style={'color': '#e74c3c', 'marginBottom': '10px'}),
            html.P("This professor may not have any co-authored publications in the database.",
                   style={'color': '#7f8c8d', 'fontStyle': 'italic'})
        ], style={'textAlign': 'center', 'padding': '20px'})
    
    # Create collaboration cards using the reusable component
    collaboration_cards = []
    for i, collab in enumerate(collaborations, 1):
        # Convert collaboration data to faculty format
        faculty_id = collab['faculty_id']
        # Remove 'f' prefix from Neo4j faculty ID to match MySQL IDs
        if isinstance(faculty_id, str) and faculty_id.startswith('f'):
            faculty_id = int(faculty_id[1:])
        favorite_status = get_faculty_favorite_status(faculty_id)
        faculty_data = {
            'id': faculty_id,
            'name': collab['faculty_name'],
            'position': collab.get('faculty_position', ''),
            'research_interest': '',  # Not available in collaboration data
            'email': '',  # Not available in collaboration data
            'phone': '',  # Not available in collaboration data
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
