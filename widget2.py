from dash import html, dcc, Input, Output, callback
from neo4j_utils import get_collaboration_network, get_faculty_names_by_school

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
        ], style={'marginBottom': '20px'}),
        
        # Collaboration network display
        html.Div(id='collaboration-network', style={'maxHeight': '600px', 'overflowY': 'auto'})
    ])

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
    Input('professor-selector', 'value')
)
def update_collaboration_network(selected_professor):
    """Update collaboration network based on selected professor"""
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
    
    # Create collaboration cards
    collaboration_cards = []
    for i, collab in enumerate(collaborations, 1):
        # Build card content dynamically based on available data
        card_content = []
        
        # Ranking badge and name
        card_content.append(html.Div([
            html.Span(f"#{i}", style={
                'backgroundColor': '#3498db',
                'color': 'white',
                'padding': '4px 8px',
                'borderRadius': '50%',
                'fontSize': '12px',
                'fontWeight': 'bold',
                'marginRight': '10px'
            }),
            html.Span(collab['faculty_name'], style={
                'fontWeight': 'bold',
                'fontSize': '16px',
                'color': '#2c3e50'
            })
        ], style={'display': 'flex', 'alignItems': 'center', 'marginBottom': '8px'}))
        
        # Add collaborator photo if available
        if collab.get('faculty_photo_url') and collab['faculty_photo_url'].strip():
            card_content.append(html.Img(
                src=collab['faculty_photo_url'],
                style={
                    'width': '100px',
                    'height': '100px',
                    'borderRadius': '50%',
                    'objectFit': 'cover',
                    'marginBottom': '5px',
                    'border': '2px solid #e0e0e0'
                },
                alt=f"Photo of {collab['faculty_name']}"
            ))
        
        # Conditionally add institute affiliation if available
        if collab.get('institute_name') and collab['institute_name'].strip():
            card_content.append(html.P(f"School: {collab['institute_name']}", 
                                    style={'color': '#34495e', 'fontSize': '14px'}))
            
        # Conditionally add position if available
        if collab.get('faculty_position') and collab['faculty_position'].strip():
            card_content.append(html.P(f"Position: {collab['faculty_position']}", 
                                    style={'color': '#34495e', 'fontSize': '14px'}))
        
        # Always show collaboration count
        card_content.append(html.P(f"Collaborations: {collab['collaboration_count']} publications", 
                                 style={'color': '#7f8c8d', 'fontSize': '14px'}))
        
        card = html.Div(card_content, style={
            'backgroundColor': 'white',
            'padding': '15px',
            'marginBottom': '10px',
            'borderRadius': '8px',
            'border': '1px solid #e0e0e0',
            'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
            'textAlign': 'center'
        })
        collaboration_cards.append(card)
    
    return html.Div([
        html.H4(f"Top 10 Co-authors for {selected_professor}", 
               style={'color': '#2c3e50', 'marginBottom': '20px', 'textAlign': 'center'}),
        html.Div(collaboration_cards)
    ])
