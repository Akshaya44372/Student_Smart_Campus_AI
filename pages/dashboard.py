import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from utils.database import load_json
from utils.helpers import calculate_dashboard_metrics, get_current_datetime_str

def render_dashboard_page():
    user = st.session_state.get("user", {})
    username = st.session_state.get("username", "User")
    role = st.session_state.get("role", "Staff")

    # Welcome Banner
    st.markdown(f"""
        <div class="banner-container">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div>
                    <div class="banner-title">Welcome back, {user.get('full_name', username)}! 👋</div>
                    <div class="banner-subtitle">Role: <b>{role}</b> | Intelligent Smart Campus Overview & Analytics</div>
                </div>
                <div style="text-align: right; background: rgba(255, 255, 255, 0.1); padding: 10px 18px; border-radius: 12px;">
                    <div style="font-size: 0.85rem; color: #94a3b8;">Current Date & Time</div>
                    <div style="font-size: 1.1rem; font-weight: 700; color: #60a5fa;">{get_current_datetime_str()}</div>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    metrics = calculate_dashboard_metrics()

    # Metric Cards Row
    m1, m2, m3, m4, m5, m6 = st.columns(6)

    with m1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Total Students</div>
                <div class="metric-value">{metrics['total_students']}</div>
            </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Male Students</div>
                <div class="metric-value" style="background: linear-gradient(90deg, #38bdf8, #60a5fa); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{metrics['male_students']}</div>
            </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Female Students</div>
                <div class="metric-value" style="background: linear-gradient(90deg, #f472b6, #fb7185); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{metrics['female_students']}</div>
            </div>
        """, unsafe_allow_html=True)

    with m4:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Announcements</div>
                <div class="metric-value" style="background: linear-gradient(90deg, #fbbf24, #f59e0b); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{metrics['total_announcements']}</div>
            </div>
        """, unsafe_allow_html=True)

    with m5:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Active Notices</div>
                <div class="metric-value" style="background: linear-gradient(90deg, #34d399, #10b981); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{metrics['total_notices']}</div>
            </div>
        """, unsafe_allow_html=True)

    with m6:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Avg CGPA</div>
                <div class="metric-value" style="background: linear-gradient(90deg, #a78bfa, #c084fc); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{metrics['avg_cgpa']}</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    students = load_json("students")
    df_students = pd.DataFrame(students) if students else pd.DataFrame()

    # Visual Analytics Charts Row
    st.markdown("### 📊 Interactive Analytics & Demographics")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### Department Wise Distribution")
        if not df_students.empty and "department" in df_students.columns:
            dept_counts = df_students["department"].value_counts().reset_index()
            dept_counts.columns = ["Department", "Count"]
            fig_dept = px.pie(
                dept_counts, 
                values="Count", 
                names="Department", 
                hole=0.45,
                color_discrete_sequence=px.colors.sequential.Darkmint
            )
            fig_dept.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#f8fafc"),
                margin=dict(t=20, b=20, l=10, r=10)
            )
            st.plotly_chart(fig_dept, use_container_width=True)
        else:
            st.info("No student department data available.")
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### Gender Ratio Breakdown")
        if not df_students.empty and "gender" in df_students.columns:
            gender_counts = df_students["gender"].value_counts().reset_index()
            gender_counts.columns = ["Gender", "Count"]
            fig_gender = px.bar(
                gender_counts, 
                x="Gender", 
                y="Count", 
                color="Gender",
                color_discrete_map={"Male": "#3b82f6", "Female": "#ec4899", "Other": "#8b5cf6"},
                text_auto=True
            )
            fig_gender.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#f8fafc"),
                margin=dict(t=20, b=20, l=10, r=10)
            )
            st.plotly_chart(fig_gender, use_container_width=True)
        else:
            st.info("No student gender data available.")
        st.markdown('</div>', unsafe_allow_html=True)

    # Line Chart & Attendance vs CGPA
    c3, c4 = st.columns(2)

    with c3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### Academic Performance (CGPA Progression)")
        if not df_students.empty and "cgpa" in df_students.columns and "year" in df_students.columns:
            cgpa_year = df_students.groupby("year")["cgpa"].mean().reset_index()
            fig_line = px.line(
                cgpa_year,
                x="year",
                y="cgpa",
                markers=True,
                line_shape="spline",
                title="Average CGPA by Academic Year"
            )
            fig_line.update_traces(line_color="#a855f7", line_width=3, marker=dict(size=8))
            fig_line.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#f8fafc")
            )
            st.plotly_chart(fig_line, use_container_width=True)
        else:
            st.info("No CGPA data available.")
        st.markdown('</div>', unsafe_allow_html=True)

    with c4:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### Attendance vs CGPA Correlation")
        if not df_students.empty and "attendance" in df_students.columns and "cgpa" in df_students.columns:
            fig_scatter = px.scatter(
                df_students,
                x="attendance",
                y="cgpa",
                color="department",
                hover_data=["name", "roll_number"],
                size="cgpa",
                labels={"attendance": "Attendance (%)", "cgpa": "CGPA"}
            )
            fig_scatter.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#f8fafc")
            )
            st.plotly_chart(fig_scatter, use_container_width=True)
        else:
            st.info("No attendance data available.")
        st.markdown('</div>', unsafe_allow_html=True)

    # Tables Row: Recent Students & Recent Activities
    t1, t2 = st.columns([3, 2])

    with t1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 👨‍🎓 Enrolled Students Directory")
        if not df_students.empty:
            display_cols = ["id", "name", "roll_number", "department", "year", "cgpa", "status"]
            valid_cols = [c for c in display_cols if c in df_students.columns]
            st.dataframe(df_students[valid_cols].head(6), use_container_width=True, hide_index=True)
        else:
            st.info("No student records found.")
        st.markdown('</div>', unsafe_allow_html=True)

    with t2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 📜 Recent System Activity Log")
        history = load_json("history")
        if history:
            df_hist = pd.DataFrame(history[:6])
            display_hist_cols = ["timestamp", "user", "activity"]
            valid_hcols = [c for c in display_hist_cols if c in df_hist.columns]
            st.dataframe(df_hist[valid_hcols], use_container_width=True, hide_index=True)
        else:
            st.info("No activity log recorded.")
        st.markdown('</div>', unsafe_allow_html=True)
