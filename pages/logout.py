import streamlit as st
from utils.auth import logout_user

def render_logout_page():
    st.markdown("""
        <div style="text-align: center; margin-top: 40px; margin-bottom: 20px;">
            <h2 style="color: #ef4444;">🚪 Sign Out of Portal</h2>
            <p style="color: #94a3b8;">Are you sure you want to end your current session?</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown('<div class="glass-card" style="text-align: center;">', unsafe_allow_html=True)
        st.warning("⚠️ Any unsaved form changes will be lost.")

        c_yes, c_no = st.columns(2)

        with c_yes:
            if st.button("🚨 Yes, Confirm Logout", use_container_width=True):
                st.toast("Logging out...", icon="👋")
                logout_user()
                st.rerun()

        with c_no:
            if st.button("↩️ Cancel & Return", use_container_width=True):
                st.session_state["current_page"] = "Dashboard"
                st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)
