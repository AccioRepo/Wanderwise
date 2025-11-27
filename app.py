import streamlit as st
import folium
from streamlit_folium import st_folium
import os

# Import backend modules
from src.data_loader import load_data, enrich_destinations
from src.ir_module import build_indices, rank_destinations
from src.nlp_module import parse_preferences
from src.planner_module import plan_itinerary

# 🎨 Custom styling
def set_background_color():
    st.markdown("""
    <style>
    .stApp {
        background:
            linear-gradient(rgba(0,0,0,0.92), rgba(0,0,0,0.92)),
            url("https://plus.unsplash.com/premium_photo-1661930618375-aafabc2bf3e7?q=80&w=799&auto=format&fit=crop");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    .main, .block-container, section.main > div, .stAppViewContainer, .stAppViewBlockContainer {
        padding: 0 !important; margin: 2% !important; max-width:100% !important;
    }
    section.main { padding-top:0 !important; transform: translateY(-2rem); }
    header[data-testid="stHeader"], div[data-testid="stSidebar"] { display:none; }
    h1,h2,h3,h4,h5,h6,p { color:white; margin:0; padding:0; }
    input, textarea, select { background-color:#fff3cd; color:#2e2e2e; border:none; border-radius:0; padding:0.1rem 0.3rem; font-size:0.85rem; }
    button {
        background-color:#f4a261; color:white; border:none; border-radius:0;
        padding:0.4rem 1rem; font-size:0.95rem; font-weight:bold; cursor:pointer; margin:0;
    }
    button:hover { background-color:#e76f51; }
    .logo-fixed { position:absolute; top:2rem; left:50%; transform:translateX(-50%); z-index:1000; }
    .nav-bar-vertical { position:absolute; top:28rem; left:2rem; display:flex; flex-direction:column; gap:1rem; z-index:2000; }
    .social-bar { position:absolute; top:2rem; right:2rem; display:flex; flex-direction:column; gap:0.5rem; z-index:2000; }
    .landing-center { position:absolute; top:50%; left:50%; transform:translate(-50%,-50%); text-align:center; z-index:1500; }
    .footer { position:fixed; bottom:0; left:0; width:100%; background-color: rgba(255,255,255,0.95);
        text-align:center; padding:0.2rem 0; font-size:0.75rem; color:#555; border-top:1px solid #ddd; z-index:999; }
    .hamburger { position: fixed; top: 0.5rem; right: 0.5rem; font-size: 2rem; cursor: pointer; z-index: 4000; }
    .hamburger-menu { display: none; position: absolute; top: 2.5rem; right: 0; background: rgba(0,0,0,0.85);
        padding: 0.5rem; border-radius: 0.3rem; z-index: 4000;}
    .hamburger:hover .hamburger-menu { display: block; }
    .hamburger-menu button { width: 100%; text-align: left; padding: 0.3rem 0.5rem; font-size: 0.85rem; }
    </style>
    <div class="footer">© 2025 WanderWise. All rights reserved.</div>
    """, unsafe_allow_html=True)

# Apply styling
set_background_color()

# Load data once
destinations, reviews, history, users = load_data()
destinations = enrich_destinations(destinations, reviews)
tfidf, tfidf_matrix, bm25, corpus = build_indices(destinations)

# Page state
if "page" not in st.session_state:
    st.session_state.page = "home"

# Fixed Logo - Top Center
logo_path = os.path.join("assets", "logo.png")
st.markdown("<div class='logo-fixed'>", unsafe_allow_html=True)
st.image(logo_path, width=300)
st.markdown("</div>", unsafe_allow_html=True)

# Vertical Nav Buttons - Top Left
st.markdown("<div class='nav-bar-vertical'>", unsafe_allow_html=True)
if st.button("Home"): st.session_state.page = "home"
if st.button("About"): st.session_state.page = "about"
st.markdown("</div>", unsafe_allow_html=True)

# Social Media Follow Buttons - Top Right
st.markdown("""
<div class='social-bar'>
    <button onclick="window.open('https://facebook.com', '_blank')">Facebook</button>
    <button onclick="window.open('https://instagram.com', '_blank')">Instagram</button>
    <button onclick="window.open('https://x.com', '_blank')">X</button>
</div>
""", unsafe_allow_html=True)

# Hamburger Menu - Top Right
st.markdown("""
<div class='hamburger'>
    &#9776;
    <div class='hamburger-menu'>
        <button onclick="window.location.href='?page=help'">Help</button>
    </div>
</div>
""", unsafe_allow_html=True)

# Pages
if st.session_state.page == "home":
    st.markdown("<div class='landing-center'>", unsafe_allow_html=True)
    st.markdown("<h1>Plan your perfect solo travel day</h1>", unsafe_allow_html=True)
    if st.button("Start Planning"): st.session_state.page = "form"
    st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.page == "form":
    st.markdown("<h3 style='color:white;'>Plan Your Next Adventure</h3>", unsafe_allow_html=True)
    country = st.selectbox("Country", ["India"])
    city = st.selectbox("City", ["Delhi","Jaipur","Agra"])
    preferences = st.text_area("Travel Preferences", placeholder="E.g., I love street food, historical sites...")
    if st.button("Generate Itinerary"):
        tags = parse_preferences(preferences)
        query = " ".join(tags)
        ranked = rank_destinations(query, destinations, tfidf, tfidf_matrix, bm25)
        st.session_state.itinerary = plan_itinerary(ranked)
        st.session_state.page = "itinerary"
    if st.button("← Back"):
        st.session_state.page = "home"

elif st.session_state.page == "itinerary":
    st.markdown("<h3 style='color:white;'>Your Day Plan</h3>", unsafe_allow_html=True)
    for stop in st.session_state.itinerary:
        st.markdown(f"<p style='color:white;'><b>{stop['Name']}</b> — {stop['Type']}</p>", unsafe_allow_html=True)
        st.markdown(f"<p style='color:white;'>⭐ {stop['Rating']:.1f} | 🔎 Score: {stop['Score']:.2f}</p>", unsafe_allow_html=True)
        st.markdown(f"<p style='color:white;'>💡 Why this? {stop['Reason']}</p>", unsafe_allow_html=True)
        st.divider()
    if st.button("View Map"):
        st.session_state.page = "map"
    if st.button("← Back"):
        st.session_state.page = "form"

elif st.session_state.page == "map":
    st.markdown("<h3 style='color:white;'>Itinerary Map</h3>", unsafe_allow_html=True)
    m = folium.Map(location=[26.9124,75.7873], zoom_start=12)
    for stop in st.session_state.itinerary:
        if "Latitude" in stop and "Longitude" in stop:
            folium.Marker(location=[stop["Latitude"], stop["Longitude"]],
                          popup=stop["Name"]).add_to(m)
    st_folium(m, width=700)
    if st.button("← Back"):
        st.session_state.page = "itinerary"

elif st.session_state.page == "about":
    st.markdown("<h3 style='color:white;'>About WanderWise</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:white;'>WanderWise is your personal solo travel planner. We help you build meaningful day plans based on your preferences, so you can explore with confidence and joy.</p>", unsafe_allow_html=True)

elif st.session_state.page == "help":
    st.markdown("<h3 style='color:white;'>Help Page</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:white;'>Need assistance? Here’s how to use WanderWise:</p>", unsafe_allow_html=True)
    st.markdown("<ul style='color:white;'><li>Select a country and city.</li><li>Enter your travel preferences.</li><li>Click 'Generate Itinerary' to see your day plan.</li><li>View map or explore other pages.</li></ul>", unsafe_allow_html=True)