from dash import html

def create_widget6():
    """Widget 6: Personalization"""
    return html.Div([
        html.H3("Personalization", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        html.Div("Personalization content will go here", style={'textAlign': 'center', 'color': '#7f8c8d'})
    ])
