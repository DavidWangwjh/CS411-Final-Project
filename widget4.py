from dash import html, dcc, Input, Output, callback
from mongodb_utils import get_all_keywords_mongodb, get_keyword_analytics_by_school_mongodb
from wordcloud import WordCloud
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import base64
from io import BytesIO


def create_widget4():
    """Widget 4: Keyword Analytics"""
    return html.Div([
        # One-shot Interval to trigger initial rendering
        dcc.Interval(
            id='wordcloud-init',
            interval=100,      # 100ms after load
            n_intervals=0,
            max_intervals=1
        ),

        html.H3(
            "Keyword Analytics",
            style={
                'textAlign': 'center',
                'color': '#34495e',
                'marginBottom': '20px'
            }
        ),

        # Container for one or two wordclouds
        html.Div([
            # Global wordcloud container
            html.Div([
                html.Img(
                    id='global-wordcloud-image',
                    src='',  # will be set by callback
                    style={'width': '100%', 'height': '400px', 'objectFit': 'contain'}
                ),
                html.Div(
                    id='global-keyword-stats',
                    style={'marginTop': '10px', 'color': '#7f8c8d'}
                )
            ], id='global-wordcloud-container'),

            # School-specific wordcloud container
            html.Div([
                html.Img(
                    id='school-wordcloud-image',
                    src='',  # will be set by callback
                    style={'width': '100%', 'height': '400px', 'objectFit': 'contain'}
                ),
                html.Div(
                    id='school-keyword-stats',
                    style={'marginTop': '10px', 'color': '#7f8c8d'}
                )
            ], id='school-wordcloud-container'),

        ], id='wordclouds-container', style={
            'display': 'flex',
            'justifyContent': 'center',
            'gap': '20px'
        })
    ], style={'padding': '20px', 'border': '1px solid #ddd', 'borderRadius': '8px'})


def generate_wordcloud_image(keywords_data, title="Keyword Analysis"):
    if not keywords_data:
        return None
    freqs = {row['keyword']: row.get('total_score', 1) for row in keywords_data}
    wc = WordCloud(
        max_font_size=50,
        max_words=50,
        background_color='white',
        width=800,
        height=400
    ).generate_from_frequencies(freqs)
    plt.figure(figsize=(10, 6))
    plt.imshow(wc.to_array(), interpolation='bilinear')
    plt.axis('off')
    plt.title(title, fontsize=14, pad=20)
    buf = BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight', dpi=150)
    buf.seek(0)
    plt.close()
    return f'data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}'


@callback(
    [Output('global-wordcloud-image', 'src'),
     Output('global-wordcloud-container', 'style'),
     Output('global-keyword-stats', 'children'),
     Output('school-wordcloud-image', 'src'),
     Output('school-wordcloud-container', 'style'),
     Output('school-keyword-stats', 'children')],
    [Input('school-selector', 'value'),
     Input('wordcloud-init', 'n_intervals')]
)
def update_keyword_analytics(selected_school, _):
    # --- Global wordcloud always shown ---
    global_data = get_all_keywords_mongodb()
    global_src = generate_wordcloud_image(global_data, "Global Research Keywords") or ""
    top_global = global_data[:5]
    stats_global = (
        "Top 5 Global Keywords (score): " + 
        " | ".join([f"{kw['keyword']} ({kw['total_score']:.1f})" for kw in top_global])
    ) if top_global else "No global keywords available"
    # Set style: centered if no school, flex=1 if school selected
    global_style = (
        {'flex': 1, 'textAlign': 'center'} 
        if selected_school 
        else {'margin': '0 auto', 'textAlign': 'center'}
    )

    # --- School-specific wordcloud only if a school is selected ---
    if selected_school:
        school_data = get_keyword_analytics_by_school_mongodb(selected_school)
        school_src = generate_wordcloud_image(school_data, f"Keywords for {selected_school}") or ""
        top_school = school_data[:5]
        stats_school = (
            f"Top 5 Keywords for {selected_school} (score): " + 
            " | ".join([f"{kw['keyword']} ({kw['total_score']:.1f})" for kw in top_school])
        ) if top_school else f"No keywords for {selected_school}"
        school_style = {'flex': 1, 'textAlign': 'center'}
    else:
        school_src = ""
        stats_school = ""
        school_style = {'display': 'none'}

    return global_src, global_style, stats_global, school_src, school_style, stats_school
