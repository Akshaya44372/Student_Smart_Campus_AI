import os
import streamlit as st
from streamlit_option_menu import option_menu

# Page Config
st.set_page_config(
    page_title="Student Smart Campus AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Utilities
from utils.database import ensure_database_exists
from utils.auth import init_session_state
from utils.helpers import get_current_datetime_str

# Page Routers
from pages.login import render_login_page
from pages.register import render_register_page
from pages.dashboard import render_dashboard_page
from pages.add_student import render_add_student_page
from pages.update_student import render_update_student_page
from pages.history import render_history_page
from pages.announcements import render_announcements_page
from pages.notices import render_notices_page
from pages.logout import render_logout_page

def load_css():
    """Inject custom CSS stylesheet."""
    css_path = os.path.join(os.path.dirname(__file__), "styles", "style.css")
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def main():
    # Initialize Core Setup
    ensure_database_exists()
    init_session_state()
    load_css()

    st.session_state["current_datetime_str"] = get_current_datetime_str()

    logged_in = st.session_state.get("logged_in", False)
    current_page = st.session_state.get("current_page", "Login")

    # If Not Logged In -> Handle Login / Register Routing
    if not logged_in:
        if current_page == "Register":
            render_register_page()
        else:
            render_login_page()

        # Render Compact Public Footer
        st.markdown("""
            <div class="custom-footer">
                🎓 <b>Student Smart Campus AI v2.0</b> | © 2026 Smart Campus Management System. All Rights Reserved.
            </div>
        """, unsafe_allow_html=True)
        return

    # Logged In Layout -> Render Sidebar & Main App Area
    with st.sidebar:
        st.markdown("""
            <div style="text-align: center; padding: 10px 0 20px 0;">
                <h3 style="color: #60a5fa; margin-bottom: 0;">🎓 SMART CAMPUS AI</h3>
                <span style="font-size: 0.75rem; color: #94a3b8; letter-spacing: 1px;">INSTITUTION PORTAL</span>
            </div>
        """, unsafe_allow_html=True)

        user = st.session_state.get("user", {})
        username = user.get("username", "User")
        role = user.get("role", "Staff")

        # Sidebar User Card
        st.markdown(f"""
            <div style="background: rgba(30, 41, 59, 0.6); border: 1px solid rgba(255,255,255,0.1); border-radius: 12px; padding: 12px; margin-bottom: 20px; text-align: center;">
                <div style="font-size: 1.1rem; font-weight: 700; color: #f8fafc;">{user.get('full_name', username)}</div>
                <div style="font-size: 0.8rem; color: #38bdf8; margin-top: 2px;">Role: {role}</div>
            </div>
        """, unsafe_allow_html=True)

        menu_items = ["Dashboard", "Add Student", "Update Student", "History", "Announcements", "Notice Board", "Logout"]
        menu_icons = ["speedometer2", "person-plus-fill", "pencil-square", "clock-history", "megaphone-fill", "clipboard-data-fill", "box-arrow-right"]

        selected = option_menu(
            menu_title="Navigation",
            options=menu_items,
            icons=menu_icons,
            menu_icon="compass",
            default_index=0 if current_page not in menu_items else menu_items.index(current_page),
            styles={
                "container": {"padding": "5!important", "background-color": "rgba(15, 23, 42, 0.4)"},
                "icon": {"color": "#60a5fa", "font-size": "16px"},
                "nav-link": {"font-size": "14px", "text-align": "left", "margin": "4px", "--hover-color": "rgba(59, 130, 246, 0.2)"},
                "nav-link-selected": {"background-color": "#3b82f6", "color": "#ffffff", "font-weight": "600"}
            }
        )

        st.session_state["current_page"] = selected

    # Breadcrumb Header
    st.markdown(f"""
        <div class="breadcrumb">
            Navigation ➔ <span>{st.session_state['current_page']}</span>
        </div>
    """, unsafe_allow_html=True)

    # Route to Selected View
    page = st.session_state["current_page"]

    if page == "Dashboard":
        render_dashboard_page()
    elif page == "Add Student":
        render_add_student_page()
    elif page == "Update Student":
        render_update_student_page()
    elif page == "History":
        render_history_page()
    elif page == "Announcements":
        render_announcements_page()
    elif page == "Notice Board":
        render_notices_page()
    elif page == "Logout":
        render_logout_page()

    # Footer
    st.markdown("""
        <div class="custom-footer">
            🎓 <b>Student Smart Campus AI v2.0</b> | Connected as <b>{}</b> ({}) | System Status: <span style="color:#10b981;">● Operational</span>
        </div>
    """.format(username, role), unsafe_allow_html=True)

if __name__ == "__main__":
    main()
