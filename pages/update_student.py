import datetime
import streamlit as st
from utils.database import load_json, save_json
from utils.validation import validate_email, validate_phone, is_unique_roll_number
from utils.helpers import log_activity

def render_update_student_page():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <h2 style="color: #60a5fa;">✏️ Update & Manage Student Records</h2>
            <p style="color: #94a3b8;">Search, edit, or delete existing student information</p>
        </div>
    """, unsafe_allow_html=True)

    students = load_json("students")
    if not students:
        st.warning("⚠️ No student records exist in the database.")
        return

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🔍 Search Student")

    search_query = st.text_input("Enter Student ID or Roll Number", placeholder="e.g. STU-2026-1001 or CS2026-01").strip()

    # Dropdown fallback / fast selector
    options_list = [f"{s.get('id')} | {s.get('name')} | ({s.get('roll_number')})" for s in students]
    selected_option = st.selectbox("Or choose from existing student directory:", ["-- Select Student --"] + options_list)

    target_student = None
    if search_query:
        query_upper = search_query.upper()
        for s in students:
            if s.get("id", "").upper() == query_upper or s.get("roll_number", "").upper() == query_upper:
                target_student = s
                break
    elif selected_option != "-- Select Student --":
        selected_id = selected_option.split(" | ")[0]
        for s in students:
            if s.get("id") == selected_id:
                target_student = s
                break

    st.markdown('</div>', unsafe_allow_html=True)

    if not target_student:
        if search_query:
            st.error(f"❌ No student matching query `{search_query}` was found.")
        return

    # Render Edit Form for Target Student
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f"### 📝 Edit Student Profile: **{target_student.get('name')}** (`{target_student.get('id')}`)")

    with st.form("update_student_form", clear_on_submit=False):
        c1, c2 = st.columns(2)

        with c1:
            name = st.text_input("👤 Full Name", value=target_student.get("name", ""))
            roll_number = st.text_input("🔢 Roll Number", value=target_student.get("roll_number", ""))
            
            depts = [
                "Computer Science & Engineering", "Electronics & Communication",
                "Electrical & Electronics", "Mechanical Engineering",
                "Civil Engineering", "Artificial Intelligence & Data Science", "Business Administration"
            ]
            current_dept = target_student.get("department", depts[0])
            dept_index = depts.index(current_dept) if current_dept in depts else 0
            department = st.selectbox("🏫 Department", depts, index=dept_index)
            
            branch = st.text_input("🌿 Branch", value=target_student.get("branch", ""))

            years = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
            curr_yr = target_student.get("year", years[0])
            year_idx = years.index(curr_yr) if curr_yr in years else 0
            year = st.selectbox("📅 Academic Year", years, index=year_idx)

            sems = [f"Semester {i}" for i in range(1, 9)]
            curr_sem = target_student.get("semester", sems[0])
            sem_idx = sems.index(curr_sem) if curr_sem in sems else 0
            semester = st.selectbox("📚 Semester", sems, index=sem_idx)

            genders = ["Male", "Female", "Other"]
            curr_g = target_student.get("gender", "Male")
            g_idx = genders.index(curr_g) if curr_g in genders else 0
            gender = st.selectbox("⚧️ Gender", genders, index=g_idx)

        with c2:
            email = st.text_input("✉️ Email", value=target_student.get("email", ""))
            phone = st.text_input("📞 Phone Number", value=target_student.get("phone", ""))
            
            dob_str = target_student.get("dob", "2004-01-01")
            try:
                dob_val = datetime.datetime.strptime(dob_str, "%Y-%m-%d").date()
            except Exception:
                dob_val = datetime.date(2004, 1, 1)
            dob = st.date_input("🎂 Date of Birth", value=dob_val)

            attendance = st.number_input("📊 Attendance (%)", min_value=0.0, max_value=100.0, value=float(target_student.get("attendance", 80.0)))
            cgpa = st.number_input("⭐ CGPA", min_value=0.0, max_value=4.0, value=float(target_student.get("cgpa", 3.5)))

            statuses = ["Active", "Inactive"]
            curr_st = target_student.get("status", "Active")
            st_idx = statuses.index(curr_st) if curr_st in statuses else 0
            status = st.selectbox("⚡ Status", statuses, index=st_idx)

            photo_url = st.text_input("🖼️ Photo URL", value=target_student.get("photo_url", ""))

        address = st.text_area("🏠 Address", value=target_student.get("address", ""))

        update_btn = st.form_submit_button("💾 Save Profile Changes", use_container_width=True)

    col_del, col_space = st.columns([1, 2])
    with col_del:
        with st.popover("🗑️ Delete Student Record"):
            st.error(f"⚠️ Are you sure you want to permanently delete **{target_student.get('name')}**?")
            confirm_del = st.button("🚨 Yes, Confirm Delete", use_container_width=True)

            if confirm_del:
                updated_students = [s for s in students if s.get("id") != target_student.get("id")]
                if save_json("students", updated_students):
                    current_user = st.session_state.get("username", "Admin")
                    log_activity(current_user, "Delete Activity", f"Deleted student record {target_student.get('name')} ({target_student.get('id')})")
                    st.success(f"🗑️ Student {target_student.get('name')} deleted successfully.")
                    st.rerun()
                else:
                    st.error("Failed to delete record.")

    if update_btn:
        if not name or not roll_number or not email or not phone:
            st.error("⚠️ Required fields cannot be empty.")
        elif not validate_email(email):
            st.error("⚠️ Invalid email format.")
        elif not validate_phone(phone):
            st.error("⚠️ Invalid phone format.")
        elif not is_unique_roll_number(roll_number, exclude_student_id=target_student.get("id")):
            st.error(f"⚠️ Roll number `{roll_number}` is already taken by another student.")
        else:
            # Update target record in-place
            for s in students:
                if s.get("id") == target_student.get("id"):
                    s["name"] = name.strip()
                    s["roll_number"] = roll_number.strip().upper()
                    s["department"] = department
                    s["branch"] = branch.strip()
                    s["year"] = year
                    s["semester"] = semester
                    s["gender"] = gender
                    s["email"] = email.strip()
                    s["phone"] = phone.strip()
                    s["address"] = address.strip()
                    s["dob"] = str(dob)
                    s["attendance"] = float(attendance)
                    s["cgpa"] = float(cgpa)
                    s["status"] = status
                    s["photo_url"] = photo_url.strip()
                    break

            if save_json("students", students):
                current_user = st.session_state.get("username", "Admin")
                log_activity(current_user, "Student Updated", f"Updated details for {name} ({target_student.get('id')})")
                st.toast("✅ Student details updated successfully!")
                st.success(f"🎉 Updated student record for **{name}**!")
                st.rerun()
            else:
                st.error("❌ Failed to save updates to database.")

    st.markdown('</div>', unsafe_allow_html=True)
