from dash import html, dcc, Input, Output, callback
from mysql_utils import get_publication_trends_by_school
import plotly.graph_objs as go

def create_widget5():
    """Widget 5: Publication Insights"""
    return html.Div([
        html.H3("Publication Trends", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        
        # Publication trends chart
        html.Div([
            dcc.Graph(
                id='publication-trends-chart',
                style={'height': '400px'}
            )
        ], style={'marginBottom': '15px'}),
        
        # Summary statistics
        html.Div(id='publication-summary', style={'textAlign': 'center', 'color': '#7f8c8d', 'marginBottom': '15px'})
    ])

@callback(
    [Output('publication-trends-chart', 'figure'),
     Output('publication-summary', 'children')],
    Input('school-selector', 'value')
)
def update_publication_trends(selected_school):
    """Update publication trends chart based on selected school"""
    if not selected_school:
        return {
            'data': [],
            'layout': {
                'title': 'Please select a school to view publication trends',
                'xaxis': {'title': 'Year'},
                'yaxis': {'title': 'Number of Publications'},
                'plot_bgcolor': 'white',
                'paper_bgcolor': 'white'
            }
        }, "Select a school to view publication data"
    
    # Get publication trends data
    trends_data = get_publication_trends_by_school(selected_school)
    
    if not trends_data:
        return {
            'data': [],
            'layout': {
                'title': f'No publication data available for {selected_school}',
                'xaxis': {'title': 'Year'},
                'yaxis': {'title': 'Number of Publications'},
                'plot_bgcolor': 'white',
                'paper_bgcolor': 'white'
            }
        }, f"No publication data found for {selected_school}"
    
    # Extract years and counts
    years = [row['publication_year'] for row in trends_data]
    counts = [row['publication_count'] for row in trends_data]
    
    # Create line chart
    trace = go.Scatter(
        x=years,
        y=counts,
        mode='lines+markers',
        name='Publications',
        line=dict(color='#3498db', width=3),
        marker=dict(size=8, color='#3498db')
    )
    
    layout = go.Layout(
        title=dict(
            text=f'Publication Trends<br>for {selected_school}',
            font=dict(
                family='Arial, sans-serif',
                size=18,
                color='#2c3e50'
            ),
            x=0.5,
            xanchor='center'
        ),
        xaxis=dict(
            title='Year',
            showgrid=True,
            gridcolor='#ecf0f1'
        ),
        yaxis=dict(
            title='Number of Publications',
            showgrid=True,
            gridcolor='#ecf0f1'
        ),
        plot_bgcolor='white',
        paper_bgcolor='white',
        margin=dict(l=50, r=50, t=70, b=50)
    )
    
    figure = {'data': [trace], 'layout': layout}
    
    # Calculate summary statistics
    total_publications = sum(counts)
    avg_per_year = total_publications / len(years) if years else 0
    max_year = max(years) if years else 0
    min_year = min(years) if years else 0
    
    summary_text = f"""
    Total Publications: {total_publications} | 
    Average per Year: {avg_per_year:.1f} | 
    Time Span: {min_year}-{max_year}
    """
    
    return figure, summary_text
