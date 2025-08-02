from dash import html

def create_widget2():
    """Widget 2: Publication Insights"""
    return html.Div([
        html.H3("Publication Insights", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        html.Div("Publication Insights content will go here", style={'textAlign': 'center', 'color': '#7f8c8d'})
    ])
