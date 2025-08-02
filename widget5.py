from dash import html

def create_widget5():
    """Widget 5: Peer-School Comparison"""
    return html.Div([
        html.H3("Peer-School Comparison", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        html.Div("Peer-School Comparison content will go here", style={'textAlign': 'center', 'color': '#7f8c8d'})
    ])
