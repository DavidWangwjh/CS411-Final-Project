from dash import html

def create_widget1():
    """Widget 1: Faculty Discovery"""
    return html.Div([
        html.H3("Faculty Discovery", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        html.Div("Faculty Discovery content will go here", style={'textAlign': 'center', 'color': '#7f8c8d'})
    ])
