from dash import html

def create_widget4():
    """Widget 4: Faculty Collaboration"""
    return html.Div([
        html.H3("Faculty Collaboration", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        html.Div("Faculty Collaboration content will go here", style={'textAlign': 'center', 'color': '#7f8c8d'})
    ])
