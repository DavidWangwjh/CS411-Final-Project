from dash import html, dcc, Input, Output, callback, State, callback_context, no_update, ALL
from mysql_utils import toggle_faculty_favorite, get_all_favorite_faculty
from faculty_card import create_faculty_card
import json

def create_widget3():
    """Widget 3: Favorite Faculty"""
    return html.Div([
        html.H3("Favorite Faculty", style={'textAlign': 'center', 'color': '#34495e', 'marginBottom': '20px'}),
        
        html.Div(id='favorite-faculty-container', style={
            'flex': '1',
            'overflowY': 'auto',
            'minHeight': '0'
        })
    ], style={'height': '100%', 'display': 'flex', 'flexDirection': 'column'})

def update_favorite_faculty_list():
    """Update favorite faculty list - shows all favorites regardless of school"""
    favorite_faculty_list = get_all_favorite_faculty()
    
    if not favorite_faculty_list:
        return html.Div(
            "No favorite faculty found.",
            style={'textAlign': 'center', 'color': '#7f8c8d', 'fontStyle': 'italic', 'padding': '20px'}
        )
    
    # Create favorite faculty cards using the reusable component
    faculty_cards = []
    for faculty in favorite_faculty_list:
        card = create_faculty_card(
            faculty=faculty, widget='widget3'
        )
        faculty_cards.append(card)
    
    return html.Div(faculty_cards)
