import streamlit as st

def login_page():
    # Hide sidebar entirely on login page
    st.markdown("""
        <style>
        [data-testid="stSidebar"] { display: none; }
        
        .login-wrapper {
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 80vh;
        }
        
        [data-testid="stForm"] {
            background: rgba(255, 255, 255, 0.8) !important;
            backdrop-filter: blur(20px) !important;
            -webkit-backdrop-filter: blur(20px) !important;
            padding: 50px 40px !important;
            border-radius: 24px !important;
            box-shadow: 0 20px 40px rgba(0,0,0,0.08), 0 1px 3px rgba(0,0,0,0.05) !important;
            border: 1px solid rgba(255, 255, 255, 1) !important;
            position: relative;
            overflow: hidden;
            margin-top: 50px;
        }
        
        /* Decorative orb inside card */
        [data-testid="stForm"]::before {
            content: '';
            position: absolute;
            top: -50px;
            right: -50px;
            width: 150px;
            height: 150px;
            background: radial-gradient(circle, rgba(37,99,235,0.1) 0%, rgba(255,255,255,0) 70%);
            border-radius: 50%;
            z-index: 0;
            pointer-events: none;
        }
        
        .login-title {
            text-align: center;
            background: linear-gradient(135deg, #1E40AF, #3B82F6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 36px;
            font-weight: 800;
            margin-bottom: 15px;
            position: relative;
            z-index: 1;
            letter-spacing: -1px;
        }
        
        .login-subtitle {
            text-align: center;
            color: #64748B;
            font-size: 16px;
            font-weight: 500;
            margin-bottom: 40px;
            position: relative;
            z-index: 1;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # We use columns to center the card
    col1, col2, col3 = st.columns([1, 1.2, 1])
    
    with col2:
        with st.form("login_form", border=False):
            st.markdown("<div class='login-title'>Sistem Perpustakaan</div>", unsafe_allow_html=True)
            st.markdown("<div class='login-subtitle'>Admin Access Portal</div>", unsafe_allow_html=True)
            
            username = st.text_input("Username", placeholder="e.g. admin")
            password = st.text_input("Password", type="password", placeholder="Enter password")
            
            st.markdown("<br>", unsafe_allow_html=True)
            submit = st.form_submit_button("Sign In", use_container_width=True, type="primary")
            
            if submit:
                # Default login for testing
                if username == "admin" and password == "admin":
                    st.session_state['logged_in'] = True
                    st.session_state['user'] = username
                    st.rerun()
                else:
                    st.error("Invalid credentials. Try: admin / admin")