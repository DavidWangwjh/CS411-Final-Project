from dash import html, dcc, Input, Output, callback
from mysql_utils import get_peer_schools_by_faculty_keywords
import plotly.graph_objs as go

def create_widget6():
    """Widget 6: Peer-School Comparison (Faculty Keywords Only)"""
    return html.Div([
        html.H3("Peer-School Comparison", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        
        # Peer schools chart
        html.Div([
            dcc.Graph(
                id='peer-schools-chart',
                style={'height': '400px'}
            )
        ], style={'marginBottom': '15px'}),
        
        # Summary statistics
        html.Div(id='peer-schools-summary', style={'textAlign': 'center', 'color': '#7f8c8d', 'marginBottom': '15px'})
    ])

@callback(
    [Output('peer-schools-chart', 'figure'),
     Output('peer-schools-summary', 'children')],
    Input('school-selector', 'value')
)
def update_peer_schools_comparison(selected_school):
    """Update peer schools comparison based on faculty keywords"""
    if not selected_school:
        return {
            'data': [],
            'layout': {
                'title': 'Please select a school to view peer comparison',
                'xaxis': {'title': 'School Name'},
                'yaxis': {'title': 'Faculty Keyword Overlap Score'},
                'plot_bgcolor': 'white',
                'paper_bgcolor': 'white'
            }
        }, "Select a school to view peer comparison data"
    
    # Get peer schools data based on faculty keywords only
    peer_schools = get_peer_schools_by_faculty_keywords(selected_school)
    
    if not peer_schools:
        return {
            'data': [],
            'layout': {
                'title': f'No peer schools found for {selected_school}',
                'xaxis': {'title': 'School Name'},
                'yaxis': {'title': 'Faculty Keyword Overlap Score'},
                'plot_bgcolor': 'white',
                'paper_bgcolor': 'white'
            }
        }, f"No peer schools data found for {selected_school}"
    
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
    
    # Calculate summary statistics
    avg_score = sum(scores) / len(scores) if scores else 0
    max_score = max(scores) if scores else 0
    min_score = min(scores) if scores else 0
    
    summary_text = f"""
    Top 10 Peer Schools Average Score: {avg_score:.2f} | 
    Score Range: {min_score:.2f}-{max_score:.2f}
    """
    
    return figure, summary_text
