import streamlit as st
import pandas as pd
import joblib

# Make app wide
st.set_page_config(page_title="Spotify Music Recommendation System", layout="wide", page_icon="🎵")

# Custom CSS for Spotify-like styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Circular+Std:wght@300;400;500;700&display=swap');
    
    /* Main app background */
    .stApp {
        background: linear-gradient(135deg, #191414 0%, #1e1e1e 50%, #121212 100%);
        color: #ffffff;
        font-family: 'Circular Std', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Title styling */
    .main-title {
        font-size: 3.5rem;
        font-weight: 700;
        color: #1DB954;
        text-align: center;
        margin: 2rem 0;
        text-shadow: 0 4px 8px rgba(29, 185, 84, 0.3);
        font-family: 'Circular Std', sans-serif;
    }
    
    .spotify-icon {
        width: 60px;
        height: 60px;
        margin-right: 20px;
        vertical-align: middle;
    }
    
    /* Container styling */
    .main-container {
        max-width: 800px;
        margin: 0 auto;
        padding: 0 1rem;
    }
    
    /* Selectbox styling */
    .stSelectbox > div > div {
        background-color: #2a2a2a;
        border: 2px solid #404040;
        border-radius: 8px;
        color: white;
    }
    
    .stSelectbox > div > div:hover {
        border-color: #1DB954;
    }
    
    /* Slider styling */
    .stSlider > div > div > div {
        color: #1DB954;
    }
    
    .stSlider .stSlider > div > div > div > div {
        background-color: #1DB954;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #1DB954 0%, #1ed760 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 12px 48px;
        font-weight: 700;
        font-size: 16px;
        font-family: 'Circular Std', sans-serif;
        transition: all 0.3s ease;
        box-shadow: 0 4px 16px rgba(29, 185, 84, 0.3);
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #1ed760 0%, #1fdf64 100%);
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(29, 185, 84, 0.4);
    }
    
    .stButton > button:active {
        transform: translateY(0px);
    }
    
    /* Recommendations section */
    .recommendations-header {
        font-size: 2rem;
        color: #1DB954;
        font-weight: 600;
        margin: 2rem 0 1rem 0;
        text-align: center;
    }
    
    .song-card {
        background: linear-gradient(135deg, #282828 0%, #181818 100%);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
    }
    
    .song-card:hover {
        border-color: rgba(29, 185, 84, 0.5);
        box-shadow: 0 6px 24px rgba(29, 185, 84, 0.1);
        transform: translateY(-2px);
    }
    
    .song-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 0.5rem;
    }
    
    .song-artist {
        font-size: 1rem;
        color: #b3b3b3;
        margin-bottom: 1rem;
    }
    
    /* Spotify link styling */
    .spotify-link {
        display: inline-block;
        background: #1DB954;
        color: white !important;
        padding: 8px 16px;
        border-radius: 20px;
        text-decoration: none !important;
        font-weight: 600;
        margin-top: 1rem;
        transition: all 0.3s ease;
    }
    
    .spotify-link:hover {
        background: #1ed760;
        text-decoration: none !important;
        color: white !important;
        transform: translateY(-1px);
    }
    
    .spotify-link:visited {
        color: white !important;
    }
    
    /* Input labels */
    .stSelectbox label, .stSlider label {
        color: #ffffff;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent 0%, #1DB954 50%, transparent 100%);
        margin: 2rem 0;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #191414;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #1DB954;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #1ed760;
    }
</style>
""", unsafe_allow_html=True)

# Load dataset + hybrid matrix
df = pd.read_csv("spotify_cleaned.csv").reset_index(drop=True)
hybrid_matrix = joblib.load("hybrid_matrix.joblib")

# Title with Spotify icon
st.markdown("""
<div class="main-title">
    <svg class="spotify-icon" viewBox="0 0 24 24" fill="#1DB954">
        <path d="M12 0C5.4 0 0 5.4 0 12s5.4 12 12 12 12-5.4 12-12S18.66 0 12 0zm5.521 17.34c-.24.359-.66.48-1.021.24-2.82-1.74-6.36-2.101-10.561-1.141-.418.122-.779-.179-.899-.539-.12-.421.18-.78.54-.9 4.56-1.021 8.52-.6 11.64 1.32.42.18.479.659.301 1.02zm1.44-3.3c-.301.42-.841.6-1.262.3-3.239-1.98-8.159-2.58-11.939-1.38-.479.12-1.02-.12-1.14-.6-.12-.48.12-1.021.6-1.141C9.6 9.9 15 10.561 18.72 12.84c.361.181.54.78.241 1.2zm.12-3.36C15.24 8.4 8.82 8.16 5.16 9.301c-.6.179-1.2-.181-1.38-.721-.18-.601.18-1.2.72-1.381 4.26-1.26 11.28-1.02 15.721 1.621.539.3.719 1.02.42 1.56-.299.421-1.02.599-1.559.3z"/>
    </svg>
    Spotify Music Recommendation System
</div>
""", unsafe_allow_html=True)

# Main container
st.markdown('<div class="main-container">', unsafe_allow_html=True)

# Dropdown for song selection
song_choice = st.selectbox("🎵 Select a song:", df['track_name'].values)

# Slider for number of recommendations
num_recs = st.slider("🎯 How many recommendations?", 5, 10, 5)

if st.button("🎶 Get Recommendations"):
    # Get the index of the selected song
    song_idx = df[df['track_name'] == song_choice].index[0]

    # Get similarity scores
    sim_scores = list(enumerate(hybrid_matrix[song_idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    # Filter out the chosen song itself
    sim_scores = [(idx, score) for idx, score in sim_scores if idx != song_idx]

    # Collect unique songs by track name (case-insensitive)
    seen_names = set()
    top_songs = []
    for idx, score in sim_scores:
        track_name = df.iloc[idx]['track_name']
        track_name_lower = track_name.lower()  # convert to lowercase for comparison
        if track_name_lower not in seen_names:
            seen_names.add(track_name_lower)    # add lowercase version
            top_songs.append((idx, score))
        if len(top_songs) >= num_recs:
            break

    st.markdown('<div class="recommendations-header">🎵 Your Personalized Recommendations</div>', unsafe_allow_html=True)

    for idx, score in top_songs:
        track_id = df.iloc[idx]['track_id']
        track_name = df.iloc[idx]['track_name']
        artist = df.iloc[idx]['track_artist']

        # Spotify track link
        spotify_url = f"https://open.spotify.com/track/{track_id}"

        # Compact song card with just title and artist
        st.markdown(f"""
        <div class="song-card">
            <div class="song-title">{track_name}</div>
            <div class="song-artist">by {artist}</div>
        </div>
        """, unsafe_allow_html=True)

        # Spotify embed player outside the card
        st.components.v1.iframe(
            f"https://open.spotify.com/embed/track/{track_id}",
            width=300,
            height=80
        )

        # Open in Spotify link outside the card
        st.markdown(f'<a href="{spotify_url}" class="spotify-link" target="_blank">▶️ Open in Spotify</a>', unsafe_allow_html=True)
        st.write("---")

st.markdown('</div>', unsafe_allow_html=True)