import datetime
import streamlit as st
from utils.database import load_json, save_json
from utils.validation import validate_email, validate_phone, is_unique_roll_number
from utils.helpers import generate_student_id, log_activity

def render_add_student_page():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <h2 style="color: #60a5fa;">➕ Enrol New Student Record</h2>
            <p style="color: #94a3b8;">Enter comprehensive student details into the smart campus database</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    # Initialize key in session state for auto student ID if not present
    if "new_student_id" not in st.session_state:
        st.session_state["new_student_id"] = generate_student_id()

    st.info(f"🆔 **Auto-Generated System ID:** `{st.session_state['new_student_id']}`")

    with st.form("add_student_form", clear_on_submit=False):
        c1, c2 = st.columns(2)

        with c1:
            name = st.text_input("👤 Full Name", placeholder="e.g. John Doe")
            roll_number = st.text_input("🔢 Roll / Registration Number", placeholder="e.g. CS2026-99").strip()
            department = st.selectbox("🏫 Department", [
                "Computer Science & Engineering",
                "Electronics & Communication",
                "Electrical & Electronics",
                "Mechanical Engineering",
                "Civil Engineering",
                "Artificial Intelligence & Data Science",
                "Business Administration"
            ])
            branch = st.text_input("🌿 Branch / Specialization", placeholder="e.g. AI & ML")
            year = st.selectbox("📅 Academic Year", ["1st Year", "2nd Year", "3rd Year", "4th Year"])
            semester = st.selectbox("📚 Semester", [f"Semester {i}" for i in range(1, 9)])
            gender = st.selectbox("⚧️ Gender", ["Male", "Female", "Other"])

        with c2:
            email = st.text_input("✉️ Student Email", placeholder="e.g. student@smartcampus.edu").strip()
            phone = st.text_input("📞 Phone Number", placeholder="e.g. +1234567890").strip()
            dob = st.date_input("🎂 Date of Birth", value=datetime.date(2004, 1, 1), min_value=datetime.date(1990, 1, 1), max_value=datetime.date(2010, 12, 31))
            attendance = st.number_input("📊 Attendance Percentage (%)", min_value=0.0, max_value=100.0, value=85.0, step=0.5)
            cgpa = st.number_input("⭐ Cumulative GPA (CGPA)", min_value=0.0, max_value=4.0, value=3.5, step=0.01)
            status = st.selectbox("⚡ Student Status", ["Active", "Inactive"])
            photo_url = st.text_input("🖼️ Photo URL / Avatar Link (Optional)", value="https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=150")

        address = st.text_area("🏠 Residential Address", placeholder="Enter full address details")

        col_save, col_reset = st.columns(2)
        with col_save:
            save_btn = st.form_submit_button("💾 Save Student Record", use_container_width=True)
        with col_reset:
            reset_btn = st.form_submit_button("🔄 Reset Form", use_container_width=True)

    if reset_btn:
        st.session_state["new_student_id"] = generate_student_id()
        st.rerun()

    if save_btn:
        # Validation checks
        if not name or not roll_number or not email or not phone or not address:
            st.error("⚠️ Mandatory fields missing. Please complete Name, Roll Number, Email, Phone, and Address.")
        elif not validate_email(email):
            st.error("⚠️ Invalid email format provided.")
        elif not validate_phone(phone):
            st.error("⚠️ Invalid phone number format provided.")
        elif not is_unique_roll_number(roll_number):
            st.error(f"⚠️ Roll number `{roll_number}` already exists in the system database.")
        else:
            students = load_json("students")
            new_student = {
                "id": st.session_state["new_student_id"],
                "name": name.strip(),
                "roll_number": roll_number.strip().upper(),
                "department": department,
                "branch": branch.strip(),
                "year": year,
                "semester": semester,
                "gender": gender,
                "email": email.strip(),
                "phone": phone.strip(),
                "address": address.strip(),
                "dob": str(dob),
                "attendance": float(attendance),
                "cgpa": float(cgpa),
                "status": status,
                "photo_url": photo_url.strip() if photo_url else "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=150"
            }

            students.append(new_student)
            if save_json("students", students):
                st.balloons()
                st.toast("🎉 Student record successfully created!", icon="✅")
                st.success(f"✅ Student **{name}** ({st.session_state['new_student_id']}) added successfully!")
                
                # Log activity
                current_username = st.session_state.get("username", "Admin")
                log_activity(current_username, "Student Added", f"Added student {name} ({new_student['id']})")
                
                # Reset new student ID for next addition
                st.session_state["new_student_id"] = generate_student_id()
            else:
                st.error("❌ Failed to save student record to database.")

    st.markdown('</div>', unsafe_allow_html=True)
