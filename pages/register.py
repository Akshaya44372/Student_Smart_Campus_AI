import streamlit as st
from utils.auth import register_user
from utils.validation import validate_email, validate_phone, validate_strong_password

def render_register_page():
    st.markdown("""
        <div style="text-align: center; margin-bottom: 25px;">
            <h1 style="color: #60a5fa; font-size: 2.3rem;">📋 User Account Registration</h1>
            <p style="color: #94a3b8;">Create a new staff or administrative campus account</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)

        with st.form("register_form", clear_on_submit=False):
            full_name = st.text_input("👤 Full Name", placeholder="e.g. Dr. Robert Vance")
            username = st.text_input("🏷️ Username", placeholder="e.g. rvance").strip()
            email = st.text_input("✉️ Email Address", placeholder="e.g. rvance@smartcampus.edu").strip()
            phone = st.text_input("📞 Phone Number", placeholder="e.g. +19876543210").strip()

            col_p1, col_p2 = st.columns(2)
            with col_p1:
                password = st.text_input("🔑 Password", type="password", placeholder="Min 8 characters").strip()
            with col_p2:
                confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Re-enter password").strip()

            role = st.selectbox("🛡️ System Role", ["Staff", "Admin"])

            submit_btn = st.form_submit_button("✨ Register Account", use_container_width=True)

        if submit_btn:
            # Validations
            if not full_name or not username or not email or not phone or not password or not confirm_password:
                st.error("⚠️ All fields are mandatory.")
            elif not validate_email(email):
                st.error("⚠️ Invalid email format. Please enter a valid email address.")
            elif not validate_phone(phone):
                st.error("⚠️ Invalid phone number format. Please provide 10-14 digits.")
            elif password != confirm_password:
                st.error("⚠️ Passwords do not match.")
            else:
                is_strong, pwd_msg = validate_strong_password(password)
                if not is_strong:
                    st.error(f"⚠️ Weak Password: {pwd_msg}")
                else:
                    success, msg = register_user(full_name, username, email, phone, password, role)
                    if success:
                        st.balloons()
                        st.success(msg)
                        st.session_state["current_page"] = "Login"
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")

        st.markdown("---")
        if st.button("⬅️ Back to Login", use_container_width=True):
            st.session_state["current_page"] = "Login"
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)
