from dash import html, dcc, Input, Output, callback
from mysql_utils import get_peer_schools_by_faculty_keywords
import plotly.graph_objs as go

def create_widget5():
    """Widget 5: Peer-School Comparison (Faculty Keywords Only)"""
    return html.Div([
        html.H3("Peer-School Comparison", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        
        # Peer schools chart
        html.Div([
            dcc.Graph(
                id='peer-schools-chart',
                style={'height': '400px'}
            )
        ], style={'marginBottom': '15px'}),
    ])

@callback(
    Output('peer-schools-chart', 'figure'),
    Input('school-selector', 'value')
)
def update_peer_schools_comparison(selected_school):
    """Update peer schools comparison based on faculty keywords"""
    if not selected_school:
        return {
            'data': [],
            'layout': {
                'title': dict(
                    text='Please select a school to view peer comparison',
                    font=dict(family='Arial, sans-serif', size=18, color='#2c3e50'),
                    x=0.5,
                    xanchor='center'
                ),
                'plot_bgcolor': 'white',
                'paper_bgcolor': 'white',
                'margin': dict(l=50, r=50, t=70, b=50)
            }
        }
    
    # Get peer schools data based on faculty keywords only
    peer_schools = get_peer_schools_by_faculty_keywords(selected_school)
    
    if not peer_schools:
        return {
            'data': [],
            'layout': {
                'title': dict(
                    text=f'No peer schools found for {selected_school}',
                    font=dict(family='Arial, sans-serif', size=18, color='#2c3e50'),
                    x=0.5,
                    xanchor='center'
                ),
                'plot_bgcolor': 'white',
                'paper_bgcolor': 'white',
                'margin': dict(l=50, r=50, t=70, b=50)
            }
        }
    
    # Extract data for bar chart
    school_names = [school['name'] for school in peer_schools]
    scores = [school['score'] for school in peer_schools]
    
    # Create bar chart
    trace = go.Bar(
        x=school_names,
        y=scores,
        marker=dict(
            color='#3498db',
            opacity=0.8
        ),
        text=scores,
        textposition='auto',
        hovertemplate='<b>%{x}</b><br>Score: %{y}<extra></extra>'
    )
    
    layout = go.Layout(
        title=dict(
            text=f'Top Peer Schools for {selected_school}<br>Based on Faculty Keywords',
            font=dict(family='Arial, sans-serif', size=18, color='#2c3e50'),
            x=0.5,
            xanchor='center'
        ),
        xaxis=dict(
            title='School Name',
            showgrid=False,
            tickangle=45
        ),
        yaxis=dict(
            title='Faculty Keyword Overlap Score',
            showgrid=True,
            gridcolor='#ecf0f1'
        ),
        plot_bgcolor='white',
        paper_bgcolor='white',
        margin=dict(l=50, r=50, t=70, b=220),
        showlegend=False
    )
    
    figure = {'data': [trace], 'layout': layout}
    
    return figure
