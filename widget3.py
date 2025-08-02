from dash import html

def create_widget3():
    """Widget 3: Keyword Analytics"""
    return html.Div([
        html.H3("Keyword Analytics", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        html.Div("Keyword Analytics content will go here", style={'textAlign': 'center', 'color': '#7f8c8d'})
    ])
