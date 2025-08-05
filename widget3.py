from dash import html, dcc, Input, Output, callback
from mongodb_utils import get_keyword_analytics_by_school_mongodb, get_all_keywords_mongodb, get_faculty_by_keyword_mongodb
from faculty_card import create_faculty_card
from wordcloud import WordCloud
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import base64
from io import BytesIO
from mysql_utils import get_faculty_favorite_status

def create_widget3():
    """Widget 3: Keyword Analytics (MongoDB)"""
    return html.Div([
        html.H3("Keyword Analytics", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        
        # Analysis type selector
        html.Div([
            html.Label(
                "Analysis Type:",
                style={'fontWeight': 'bold', 'marginBottom': '8px', 'display': 'block'}
            ),
            dcc.Dropdown(
                id='keyword-analysis-type',
                options=[
                    {'label': 'Global Keywords', 'value': 'global'},
                    {'label': 'School-Specific Keywords', 'value': 'school'},
                    {'label': 'Faculty by Keyword', 'value': 'faculty'}
                ],
                value='global',
                style={'width': '100%', 'marginBottom': '10px'}
            )
        ], style={'marginBottom': '15px'}),
        
        # Keyword input for faculty analysis
        html.Div(id='keyword-input-container', style={'display': 'none'}, children=[
            html.Label("Enter Keyword:", style={'fontWeight': 'bold', 'marginBottom': '8px', 'display': 'block'}),
            dcc.Input(
                id='keyword-input',
                type='text',
                placeholder='e.g., machine learning, AI, healthcare...',
                style={'width': '99%', 'padding': '8px', 'border': '1px solid #ddd', 'borderRadius': '4px', 'marginBottom': '10px'}
            )
        ]),
        
        # Keyword cloud container - will be hidden when no data
        html.Div([
            html.Img(id='wordcloud-image', style={'width': '100%', 'height': '400px', 'objectFit': 'contain'})
        ], id='wordcloud-container', style={'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}),
        
        # Keyword statistics
        html.Div(id='keyword-stats', style={'marginBottom': '15px'}),
        
        # Faculty list for keyword analysis
        html.Div(id='faculty-by-keyword', style={'display': 'none'})
    ])

def generate_wordcloud_image(keywords_data, title="Keyword Analysis"):
    """Generate wordcloud image using MongoDB keyword data"""
    if not keywords_data:
        return None
    
    try:
        # Create word frequency dictionary using total_score for better visualization
        word_freq = {row['keyword']: row['total_score'] for row in keywords_data}
        
        # Generate wordcloud using MongoDB data
        wordcloud = WordCloud(
            max_font_size=50, 
            max_words=50, 
            background_color="white",
            width=800,
            height=400
        ).generate_from_frequencies(word_freq)
        
        # Create matplotlib figure
        plt.figure(figsize=(10, 6))
        plt.imshow(wordcloud, interpolation="bilinear")
        plt.axis("off")
        plt.title(title, fontsize=14, pad=20)
        
        # Save to BytesIO buffer
        img_buffer = BytesIO()
        plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=150)
        img_buffer.seek(0)
        plt.close()
        
        # Encode to base64
        encoded_image = base64.b64encode(img_buffer.getvalue()).decode()
        return f'data:image/png;base64,{encoded_image}'
        
    except Exception as e:
        print(f"Error generating wordcloud: {e}")
        return None

@callback(
    [Output('keyword-input-container', 'style'),
     Output('faculty-by-keyword', 'style')],
    Input('keyword-analysis-type', 'value')
)
def update_analysis_interface(analysis_type):
    """Show/hide interface elements based on analysis type"""
    if analysis_type == 'faculty':
        return {'display': 'block'}, {'display': 'block'}
    else:
        return {'display': 'none'}, {'display': 'none'}

@callback(
    [Output('wordcloud-image', 'src'),
     Output('wordcloud-container', 'style'),
     Output('keyword-stats', 'children'),
     Output('faculty-by-keyword', 'children')],
    [Input('school-selector', 'value'),
     Input('keyword-analysis-type', 'value'),
     Input('keyword-input', 'value')]
)
def update_keyword_analytics(selected_school, analysis_type, keyword_input):
    """Update keyword analytics based on selected school and analysis type"""
    
    # Faculty by keyword analysis
    if analysis_type == 'faculty':
        if not keyword_input:
            return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, "Enter a keyword to find faculty", []
        
        faculty_list = get_faculty_by_keyword_mongodb(keyword_input)
        
        if not faculty_list:
            return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, f"No faculty found for keyword: {keyword_input}", []
        
        # Create faculty cards using the reusable component
        faculty_cards = []
        for i, faculty in enumerate(faculty_list, 1):
            # Fetch favorite status from MySQL using the correct faculty ID
            faculty_id = faculty.get('id', 0)
            favorite_status = get_faculty_favorite_status(faculty_id)
            faculty_data = {
                'id': faculty_id,
                'name': faculty['name'],
                'position': faculty['position'],
                'research_interest': '',
                'email': '',
                'phone': '',
                'photo_url': faculty['photo_url'],
                'favorite': favorite_status,
                'institute_name': faculty['university_name'],
                'keyword_score': faculty['keyword_score']
            }
            card = create_faculty_card(
                faculty=faculty_data,
                widget='widget3',
                custom_styles={'width': '300px', 'marginRight': '15px', 'flexShrink': '0'},
                rank=i
            )
            faculty_cards.append(card)
        
        # Create horizontal scrolling container
        horizontal_container = html.Div(
            faculty_cards,
            style={
                'display': 'flex',
                'overflowX': 'auto',
                'padding': '10px 0',
                'gap': '15px'
            }
        )
        
        return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, f"Faculty specializing in '{keyword_input}':", horizontal_container
    
    # Global keyword analysis
    elif analysis_type == 'global':
        keywords_data = get_all_keywords_mongodb()
        
        if not keywords_data:
            return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, "No keyword data available"
        
        # Generate wordcloud
        wordcloud_src = generate_wordcloud_image(keywords_data, "Global Research Keywords")
        
        if wordcloud_src is None:
            return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, "Error generating wordcloud"
        
        # Create statistics
        top_keywords = keywords_data[:10]
        stats_text = f"Top 10 Global Keywords: {' | '.join([f'{kw['keyword']} ({kw['total_score']:.1f})' for kw in top_keywords])}"
        
        return wordcloud_src, {'marginBottom': '15px', 'textAlign': 'center', 'display': 'block'}, stats_text, []
    
    # School-specific analysis
    else:
        if not selected_school:
            return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, "Select a school to view keyword data", []
        
        keywords_data = get_keyword_analytics_by_school_mongodb(selected_school)
        
        if not keywords_data:
            return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, f"No keyword data found for {selected_school}", []
        
        # Generate wordcloud
        wordcloud_src = generate_wordcloud_image(keywords_data, f"Research Keywords for {selected_school}")
        
        if wordcloud_src is None:
            return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, f"Error generating wordcloud for {selected_school}", []
        
        # Create statistics
        top_keywords = keywords_data[:10]
        stats_text = f"Top 10 Keywords for {selected_school}: {' | '.join([f'{kw['keyword']} ({kw['total_score']:.1f})' for kw in top_keywords])}"
        
        return wordcloud_src, {'marginBottom': '15px', 'textAlign': 'center', 'display': 'block'}, stats_text, []
