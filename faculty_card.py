from dash import html

def create_faculty_card(faculty, custom_styles=None, rank=None, widget=None):
    """
    Create a reusable faculty card component
    
    Args:
        faculty (dict): Faculty data dictionary
        custom_styles (dict): Custom styles to override defaults
        rank (int): Optional rank number to display as badge (top left)
        widget (str): Widget identifier (e.g., 'widget1', 'widget6') for button ID
    """
    
    # Default styles
    default_styles = {
        'backgroundColor': 'white',
        'padding': '15px',
        'marginBottom': '10px',
        'borderRadius': '8px',
        'border': '1px solid #e0e0e0',
        'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
        'textAlign': 'center',
        'position': 'relative'  # Enable absolute positioning
    }
    
    # Merge custom styles with defaults
    card_styles = {**default_styles, **(custom_styles or {})}
    
    # Build card content
    card_content = []
    
    # Faculty name on its own line
    name_style = {'color': '#2c3e50', 'marginBottom': '8px', 'fontSize': '16px', 'textAlign': 'center'}
    
    card_content.append(html.H4(faculty['name'], style=name_style))
    
    # Add faculty photo if available
    if faculty.get('photo_url') and faculty['photo_url'].strip():
        photo_style = {
            'width': '100px',
            'height': '100px',
            'borderRadius': '50%',
            'objectFit': 'cover',
            'marginBottom': '5px',
            'border': '2px solid #e0e0e0'
        }
        
        card_content.append(html.Img(
            src=faculty['photo_url'],
            style=photo_style,
            alt=f"Photo of {faculty['name']}"
        ))
    
    # Conditionally add other attributes if they have values
    text_style = {'color': '#34495e', 'marginBottom': '5px', 'fontSize': '14px'}

    # Add institute affiliation for collaboration cards
    if faculty.get('institute_name'):
        card_content.append(html.P(f"University: {faculty['institute_name']}", style=text_style))
    
    if faculty.get('position') and faculty['position'].strip():
        card_content.append(html.P(f"Position: {faculty['position']}", style=text_style))
    
    if faculty.get('research_interest') and faculty['research_interest'].strip():
        card_content.append(html.P(f"Research: {faculty['research_interest']}", style=text_style))
    
    # Contact info with different styling
    contact_style = {'color': '#27ae60', 'fontWeight': 'bold', 'marginBottom': '5px', 'fontSize': '14px'}
    
    if faculty.get('email') and faculty['email'].strip():
        card_content.append(html.P(f"Email: {faculty['email']}", style=contact_style))
    
    if faculty.get('phone') and faculty['phone'].strip():
        # Set marginBottom to 0 for the last element
        contact_style['marginBottom'] = '0px'
        card_content.append(html.P(f"Phone: {faculty['phone']}", style=contact_style))
    
    # Add collaboration count for collaboration cards
    if faculty.get('collaboration_count'):
        card_content.append(html.P(f"Collaborations: {faculty['collaboration_count']}",style=contact_style))
    
    # Add keyword score for widget3 faculty analysis
    if faculty.get('keyword_score'):
        card_content.append(html.P(f"Keyword Score: {faculty['keyword_score']:.2f}", style=contact_style))
    
    # Add favorite button to the main content
    button_id = {'type': 'fav-btn', 'faculty_id': faculty['id'], 'widget': widget}

    card_content.append(
        html.Button(
            '★' if faculty.get('favorite') else '☆',
            id=button_id,
            n_clicks=0,
            style={
            'position': 'absolute',
            'top': '10px',
            'right': '10px',
            'backgroundColor': 'transparent',
            'border': 'none',
            'fontSize': '20px',
            'cursor': 'pointer',
            'zIndex': '10',
            'padding': '5px',
            'minWidth': '30px',
            'minHeight': '30px',
            'color': '#FFD700'  # Yellow color for the star
            }
        )
    )
    
    # Add ranking badge if provided
    if rank is not None:
        ranking_badge = html.Span(f"#{rank}", style={
            'backgroundColor': '#3498db',
            'color': 'white',
            'padding': '4px 8px',
            'borderRadius': '50%',
            'fontSize': '12px',
            'fontWeight': 'bold'
        })
        
        card_content.append(html.Div(
            ranking_badge,
            style={
                'position': 'absolute',
                'top': '10px',
                'left': '10px',
                'zIndex': '10'
            }
        ))
    
    return html.Div(card_content, style=card_styles) 