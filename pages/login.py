import streamlit as st
from utils.auth import authenticate_user, login_user

def render_login_page():
    st.markdown("""
        <div style="text-align: center; margin-bottom: 30px;">
            <h1 style="color: #60a5fa; font-size: 2.5rem; margin-bottom: 5px;">🎓 Student Smart Campus AI</h1>
            <p style="color: #94a3b8; font-size: 1.1rem;">Next-Generation Intelligent Campus Management Portal</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("<h3 style='text-align: center; color: #f8fafc; margin-bottom: 20px;'>🔐 Portal Authentication</h3>", unsafe_allow_html=True)

        with st.form("login_form", clear_on_submit=False):
            username = st.text_input("👤 Username", placeholder="Enter your username (e.g., admin, staff)").strip()
            
            show_pwd = st.checkbox("👁️ Show Password")
            pwd_type = "text" if show_pwd else "password"
            password = st.text_input("🔑 Password", type=pwd_type, placeholder="Enter your password").strip()

            remember_me = st.checkbox("📌 Remember Me")
            
            submit_btn = st.form_submit_button("🚀 Sign In to Portal", use_container_width=True)

        if submit_btn:
            if not username or not password:
                st.error("⚠️ Please fill in both Username and Password fields.")
            else:
                user_record = authenticate_user(username, password)
                if user_record:
                    st.success(f"🎉 Welcome back, {user_record.get('full_name')}! Redirecting...")
                    login_user(user_record)
                    st.rerun()
                else:
                    st.error("❌ Invalid Username or Password. Please check your credentials.")

        st.markdown("---")
        
        col_reg, col_forgot = st.columns(2)
        with col_reg:
            if st.button("📝 Register New Account", use_container_width=True):
                st.session_state["current_page"] = "Register"
                st.rerun()

        with col_forgot:
            with st.popover("❓ Forgot Password?"):
                st.info("💡 For security reasons, password resets must be requested via your Campus System Administrator.")
                st.markdown("**Admin Support Contact:** `admin@smartcampus.edu`")

        st.markdown('</div>', unsafe_allow_html=True)

        # Demo Credentials Box
        with st.expander("🔑 Demo Credentials Quick Reference"):
            st.markdown("""
            - **Admin Account**: Username: `admin` | Password: `AdminPassword123!`
            - **Staff Account**: Username: `staff` | Password: `StaffPassword123!`
            """)
