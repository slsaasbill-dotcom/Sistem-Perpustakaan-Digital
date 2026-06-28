import streamlit as st
import data_manager as dm

# Import Views
from views.dashboard import render_dashboard
from views.books import render_books
from views.members import render_members
from views.transactions import render_transactions
from views.sirkulasi import render_sirkulasi
from auth import login_page

# Page Configuration
st.set_page_config(page_title="Sistem Perpustakaan", layout="wide")

# VASTLY UPGRADED CSS (Premium SaaS Aesthetic)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
    
    /* Global Typography & Background */
    html, body, [class*="css"]  {
        font-family: 'Outfit', sans-serif !important;
    }
    
    .stApp {
        background: #f4f7fb;
        background-image: 
            radial-gradient(at 40% 20%, hsla(228,100%,74%,0.15) 0px, transparent 50%),
            radial-gradient(at 80% 0%, hsla(189,100%,56%,0.15) 0px, transparent 50%),
            radial-gradient(at 0% 50%, hsla(355,100%,93%,0.2) 0px, transparent 50%);
        background-attachment: fixed;
    }

    /* Hide Default Chrome */
    div[data-testid="stSidebarNav"] { display: none; }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Clean Top Header (Remove White Bar & Deploy Button) */
    header[data-testid="stHeader"] {
        background: transparent !important;
    }
    .stAppDeployButton {
        display: none !important;
    }
    
    /* Glassmorphic Sidebar */
    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.6) !important;
        backdrop-filter: blur(20px) !important;
        -webkit-backdrop-filter: blur(20px) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.8) !important;
    }
    
    /* Sidebar Title */
    .sidebar-title { 
        font-size: 28px; 
        font-weight: 800; 
        background: linear-gradient(135deg, #2563EB, #7C3AED);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 30px; 
        text-align: center;
        letter-spacing: -0.5px;
    }
    
    /* Transform Radio Buttons into Sleek Sidebar Menu */
    [data-testid="stRadio"] div[role="radiogroup"] > label > div:first-child {
        display: none !important; /* Hides the ugly radio circle */
    }
    
    [data-testid="stRadio"] div[role="radiogroup"] > label {
        padding: 12px 16px !important;
        border-radius: 10px !important;
        margin-bottom: 6px !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
        cursor: pointer !important;
        background: transparent !important;
        border: 1px solid transparent !important;
    }
    
    [data-testid="stRadio"] div[role="radiogroup"] > label:hover {
        background: rgba(37, 99, 235, 0.05) !important;
    }
    
    /* Style the actively selected menu item */
    [data-testid="stRadio"] div[role="radiogroup"] > label:has(input:checked) {
        background: rgba(37, 99, 235, 0.1) !important;
        color: #1E40AF !important;
        font-weight: 700 !important;
        border-left: 4px solid #2563EB !important;
        border-radius: 0 10px 10px 0 !important;
    }
    
    /* Visual Hierarchy */
    h2 { 
        font-family: 'Outfit', sans-serif;
        font-weight: 800 !important; 
        font-size: 32px !important;
        color: #0F172A !important;
        letter-spacing: -0.5px;
        margin-bottom: 4px !important;
        padding-top: 10px !important;
    }
    h3 { 
        font-family: 'Outfit', sans-serif;
        font-weight: 700 !important; 
        font-size: 20px !important;
        color: #1E293B !important;
        margin-top: 24px !important;
        margin-bottom: 16px !important;
    }
    .stMarkdown p {
        font-family: 'Outfit', sans-serif; 
        color: #475569 !important;
        font-size: 16px !important;
        line-height: 1.5 !important;
    }
    hr {
        margin-top: 32px !important;
        margin-bottom: 32px !important;
        border-color: #E2E8F0 !important;
    }
    
    /* Beautiful Buttons */
    [data-testid="stButton"] > button {
        background: linear-gradient(135deg, #2563EB 0%, #4F46E5 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        letter-spacing: 0.3px !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2) !important;
    }
    [data-testid="stButton"] > button:hover {
        transform: translateY(-2px) scale(1.02) !important;
        box-shadow: 0 8px 20px rgba(37, 99, 235, 0.3) !important;
        color: white !important;
    }
    [data-testid="stButton"] > button:active {
        transform: translateY(0) scale(0.98) !important;
        box-shadow: 0 2px 4px rgba(37, 99, 235, 0.2) !important;
        color: white !important;
        border: none !important;
    }
    [data-testid="stButton"] > button:focus {
        color: white !important;
        outline: none !important;
        border: none !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.4) !important;
    }
    
    /* DataFrames and Tables */
    [data-testid="stDataFrame"] {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid rgba(226, 232, 240, 0.8);
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    
    /* Containers / Cards */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.8) !important;
        backdrop-filter: blur(10px) !important;
        border: 1px solid rgba(255, 255, 255, 0.5) !important;
        border-radius: 20px !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.03) !important;
        padding: 10px !important;
        transition: transform 0.3s ease;
    }
    
    /* Tabs Redesign */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: rgba(255,255,255,0.5);
        padding: 5px;
        border-radius: 14px;
        border-bottom: none !important;
    }
    .stTabs [data-baseweb="tab"] {
        height: 45px;
        background-color: transparent;
        border-radius: 10px;
        padding: 0 20px;
        color: #64748B;
        font-weight: 600;
        border: none !important;
        transition: all 0.2s ease;
    }
    .stTabs [aria-selected="true"] {
        background: white !important;
        color: #2563EB !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05) !important;
    }
    
    /* Dashboard Title Animation */
    @keyframes gradientFade {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    .main-header {
        font-size: 42px;
        font-weight: 800;
        background: linear-gradient(to right, #1E40AF, #3B82F6, #7C3AED);
        background-size: 200% auto;
        color: #000;
        background-clip: text;
        text-fill-color: transparent;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradientFade 5s ease infinite;
        margin-top: 10px;
        margin-bottom: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

dm.init_data()

# Routing Logic
if not st.session_state['logged_in']:
    login_page()
else:
    # Sidebar
    st.sidebar.markdown("<div class='sidebar-title'>Manajemen Perpustakaan</div>", unsafe_allow_html=True)
    
    with st.sidebar.container():
        st.markdown(f"<div style='text-align: center; color: #64748b; font-weight: 500; margin-bottom: 20px;'>Welcome back, <br><span style='font-size: 20px; font-weight: 700; color: #0f172a;'>{st.session_state.get('user', 'Admin')}</span></div>", unsafe_allow_html=True)
        
        menu = st.radio(
            "Main Navigation",
            [
                "Dashboard", 
                "Katalog & Inventaris", 
                "Keanggotaan", 
                "Sirkulasi", 
                "Laporan & Riwayat"
            ],
            label_visibility="collapsed"
        )
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        if st.button("Logout", use_container_width=True):
            st.session_state['logged_in'] = False
            st.rerun()

    # Main Content Header
    st.markdown("<div class='main-header'>Portal Manajemen Perpustakaan</div>", unsafe_allow_html=True)
    
    # Render view based on selection
    if menu == "Dashboard":
        render_dashboard()
    elif menu == "Katalog & Inventaris":
        render_books()
    elif menu == "Keanggotaan":
        render_members()
    elif menu == "Sirkulasi":
        render_sirkulasi()
    elif menu == "Laporan & Riwayat":
        render_transactions()