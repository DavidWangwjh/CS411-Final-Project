from dash import html, dcc, Input, Output, callback, State, callback_context, no_update, ALL
from mysql_utils import get_faculty_by_university, get_faculty_positions_by_university, toggle_faculty_favorite
from faculty_card import create_faculty_card
import json

def create_widget1():
    """Widget 1: Faculty Discovery/Explorer"""
    return html.Div([
        html.H3("Faculty Discovery", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        
        # Filter toggle button and filters container
        html.Div([
            # Filter toggle button (top right)
            html.Button(
                "🔍 Filters",
                id='filter-toggle-btn',
                style={
                    'position': 'absolute',
                    'top': '-50px',
                    'right': '5px',
                    'backgroundColor': '#3498db',
                    'color': 'white',
                    'border': 'none',
                    'padding': '8px 12px',
                    'borderRadius': '4px',
                    'cursor': 'pointer',
                    'fontSize': '12px'
                }
            ),
            
            # Filters container (initially hidden)
            html.Div(id='filters-container', style={
                'display': 'none',
                'marginBottom': '15px',
                'padding': '15px',
                'backgroundColor': '#f8f9fa',
                'borderRadius': '8px',
                'border': '1px solid #e9ecef'
            }, children=[
                html.Div([
                    # Name filter
                    html.Div([
                        html.Label("Name:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                        dcc.Input(
                            id='faculty-name-filter',
                            type='text',
                            placeholder='Filter by name...',
                            style={'width': '95%', 'padding': '8px', 'border': '1px solid #ddd', 'borderRadius': '4px'}
                        )
                    ], style={'marginBottom': '10px'}),
                    
                    # Position filter
                    html.Div([
                        html.Label("Position:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                        dcc.Dropdown(
                            id='faculty-position-filter',
                            placeholder='Select position...',
                            style={'width': '100%'}
                        )
                    ], style={'marginBottom': '10px'}),
                    
                    # Research interest filter
                    html.Div([
                        html.Label("Research Interest:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                        dcc.Input(
                            id='faculty-research-filter',
                            type='text',
                            placeholder='Filter by research interest...',
                            style={'width': '95%', 'padding': '8px', 'border': '1px solid #ddd', 'borderRadius': '4px'}
                        )
                    ], style={'marginBottom': '10px'}),
                    
                    # Clear filters button
                    html.Button(
                        "Clear Filters",
                        id='clear-faculty-filters',
                        style={
                            'backgroundColor': '#e74c3c',
                            'color': 'white',
                            'border': 'none',
                            'padding': '8px 16px',
                            'borderRadius': '4px',
                            'cursor': 'pointer',
                            'fontSize': '12px'
                        }
                    )
                ])
            ])
        ], style={'position': 'relative'}),
        
        # Faculty list container - now flex with auto overflow
        html.Div(id='faculty-list-container', style={
            'flex': '1',
            'overflowY': 'auto',
            'minHeight': '0'
        })
    ], style={'height': '100%', 'display': 'flex', 'flexDirection': 'column'})

@callback(
    Output('filters-container', 'style'),
    Input('filter-toggle-btn', 'n_clicks'),
    State('filters-container', 'style'),
    prevent_initial_call=True
)
def toggle_filters(n_clicks, current_style):
    """Toggle the visibility of filters"""
    if not n_clicks:
        return no_update
    
    if current_style is None:
        current_style = {}
    
    # Toggle display
    if current_style.get('display') == 'none':
        current_style['display'] = 'block'
    else:
        current_style['display'] = 'none'
    
    # Ensure other styles are preserved
    current_style.update({
        'marginBottom': '15px',
        'padding': '15px',
        'backgroundColor': '#f8f9fa',
        'borderRadius': '8px',
        'border': '1px solid #e9ecef'
    })
    
    return current_style

@callback(
    Output('faculty-list-container', 'children', allow_duplicate=True),
    [Input('faculty-name-filter', 'value'),
     Input('faculty-position-filter', 'value'),
     Input('faculty-research-filter', 'value'),
     Input('school-selector', 'value')],
    prevent_initial_call=True
)
def update_faculty_list(name_filter, position_filter, research_filter, selected_school):
    print(f"Widget1: update_faculty_list called - name_filter: {name_filter}, position_filter: {position_filter}, research_filter: {research_filter}, selected_school: {selected_school}")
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
    print(f"Widget1: update_faculty_list called - faculty_list: {faculty_list[0]}")
    # Create faculty cards using the reusable component
    faculty_cards = []
    for faculty in faculty_list:
        card = create_faculty_card(faculty=faculty, widget='widget1')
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
        return []
    
    positions = get_faculty_positions_by_university(selected_school)
    return [{'label': pos, 'value': pos} for pos in positions]
