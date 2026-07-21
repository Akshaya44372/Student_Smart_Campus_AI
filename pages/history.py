import streamlit as st
import pandas as pd
from utils.database import load_json, save_json
from utils.helpers import convert_to_csv, log_activity

def render_history_page():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <h2 style="color: #60a5fa;">📜 System Activity Audit History</h2>
            <p style="color: #94a3b8;">Trace all administrative actions, logins, updates, and database modifications</p>
        </div>
    """, unsafe_allow_html=True)

    history = load_json("history")
    if not history:
        st.info("ℹ️ No system activity logged yet.")
        return

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    c_search, c_filter, c_user = st.columns([2, 1, 1])

    with c_search:
        search_query = st.text_input("🔍 Search Activity Logs", placeholder="Search by activity, user, or detail...").strip().lower()

    activity_types = sorted(list({h.get("activity", "") for h in history if h.get("activity")}))
    with c_filter:
        selected_type = st.selectbox("🎯 Filter Activity", ["All Activities"] + activity_types)

    users_list = sorted(list({h.get("user", "") for h in history if h.get("user")}))
    with c_user:
        selected_user = st.selectbox("👤 Filter User", ["All Users"] + users_list)

    # Filter logic
    filtered_history = history
    if selected_type != "All Activities":
        filtered_history = [h for h in filtered_history if h.get("activity") == selected_type]

    if selected_user != "All Users":
        filtered_history = [h for h in filtered_history if h.get("user") == selected_user]

    if search_query:
        filtered_history = [
            h for h in filtered_history 
            if search_query in h.get("activity", "").lower()
            or search_query in h.get("user", "").lower()
            or search_query in h.get("details", "").lower()
            or search_query in h.get("timestamp", "").lower()
        ]

    st.markdown('</div>', unsafe_allow_html=True)

    # Top action bar: CSV Export and Clear History
    col_dl, col_clear = st.columns([1, 1])
    with col_dl:
        csv_data = convert_to_csv(filtered_history)
        st.download_button(
            label="📥 Export Activity Log (CSV)",
            data=csv_data,
            file_name="campus_activity_history.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col_clear:
        role = st.session_state.get("role", "Staff")
        if role == "Admin":
            with st.popover("🗑️ Clear Audit History"):
                st.error("⚠️ Danger Zone: Are you sure you want to purge all activity records?")
                if st.button("🚨 Confirm Clear History", use_container_width=True):
                    current_user = st.session_state.get("username", "Admin")
                    save_json("history", [])
                    log_activity(current_user, "Delete Activity", "Cleared all system audit log records")
                    st.success("Activity history purged.")
                    st.rerun()
        else:
            st.caption("🔒 Only Admin accounts can purge audit logs.")

    st.markdown("<br>", unsafe_allow_html=True)

    # Display Data Table
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f"#### Log Entries ({len(filtered_history)} records)")

    if filtered_history:
        df_history = pd.DataFrame(filtered_history)
        cols = ["timestamp", "user", "activity", "details"]
        valid_cols = [c for c in cols if c in df_history.columns]
        st.dataframe(df_history[valid_cols], use_container_width=True, hide_index=True)
    else:
        st.info("No activity records matched your filter criteria.")

    st.markdown('</div>', unsafe_allow_html=True)
