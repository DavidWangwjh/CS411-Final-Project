from dash import html, dcc, Input, Output, callback
from mysql_utils import get_keyword_analytics_by_school
from wordcloud import WordCloud
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import base64
from io import BytesIO

def create_widget3():
    """Widget 3: Keyword Analytics"""
    return html.Div([
        html.H3("Keyword Analytics", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        
        # Keyword cloud container - will be hidden when no data
        html.Div([
            html.Img(id='wordcloud-image', style={'width': '100%', 'height': '500px', 'objectFit': 'contain'})
        ], id='wordcloud-container', style={'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}),
        
        # Keyword list
        html.Div(id='keyword-list', style={'textAlign': 'center', 'color': '#7f8c8d'})
    ])

def generate_wordcloud_image(keywords_data, school_name):
    """Generate wordcloud image using simple matplotlib approach"""
    if not keywords_data:
        return None
    
    try:
        # Create word frequency dictionary
        word_freq = {row['keyword']: row['publication_count'] for row in keywords_data}
        
        # Generate wordcloud using simple approach
        wordcloud = WordCloud(
            max_font_size=50, 
            max_words=50, 
            background_color="white"
        ).generate_from_frequencies(word_freq)
        
        # Create matplotlib figure
        plt.figure()
        plt.imshow(wordcloud, interpolation="bilinear")
        plt.axis("off")
        plt.title(f'Top 50 Research Keywords for {school_name}', fontsize=10, pad=20)
        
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
    [Output('wordcloud-image', 'src'),
     Output('wordcloud-container', 'style'),
     Output('keyword-list', 'children')],
    Input('school-selector', 'value')
)
def update_keyword_analytics(selected_school):
    """Update keyword cloud based on selected school"""
    if not selected_school:
        return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, "Select a school to view keyword data"
    
    # Get keyword analytics data
    keywords_data = get_keyword_analytics_by_school(selected_school)
    
    if not keywords_data:
        return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, f"No keyword data found for {selected_school}"
    
    # Generate wordcloud image
    wordcloud_src = generate_wordcloud_image(keywords_data, selected_school)
    
    if wordcloud_src is None:
        return "", {'marginBottom': '15px', 'textAlign': 'center', 'display': 'none'}, f"Error generating wordcloud for {selected_school}"
    
    # Show the container and return the image
    container_style = {'marginBottom': '15px', 'textAlign': 'center', 'display': 'block'}
    
    # Create keyword list summary
    keywords = [row['keyword'] for row in keywords_data]
    counts = [row['publication_count'] for row in keywords_data]
    top_keywords = keywords[:10]
    keyword_text = " | ".join([f"{kw} ({counts[i]})" for i, kw in enumerate(top_keywords)])
    
    return wordcloud_src, container_style, f"Top 10 keywords: {keyword_text}"
