import datetime
import streamlit as st
from utils.database import load_json, save_json
from utils.helpers import log_activity

def render_announcements_page():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <h2 style="color: #60a5fa;">📢 Campus Announcements & Broadcasts</h2>
            <p style="color: #94a3b8;">Publish campus-wide news, events, and urgent notifications</p>
        </div>
    """, unsafe_allow_html=True)

    announcements = load_json("announcements")
    current_username = st.session_state.get("username", "Admin")

    # Create Announcement Form in Expander or Popover
    with st.expander("➕ Create New Announcement", expanded=False):
        with st.form("add_announcement_form", clear_on_submit=True):
            title = st.text_input("📢 Announcement Title", placeholder="e.g. Campus Cultural Fest 2026")
            description = st.text_area("📝 Description & Details", placeholder="Enter full details...")
            
            c1, c2 = st.columns(2)
            with c1:
                priority = st.selectbox("🎯 Priority Level", ["High", "Medium", "Low"])
            with c2:
                publish_date = st.date_input("📅 Publish Date", value=datetime.date.today())

            submit_ann = st.form_submit_button("🚀 Publish Announcement", use_container_width=True)

        if submit_ann:
            if not title or not description:
                st.error("⚠️ Title and Description are required.")
            else:
                new_ann = {
                    "id": f"ANN-{len(announcements) + 101}",
                    "title": title.strip(),
                    "description": description.strip(),
                    "priority": priority,
                    "publish_date": str(publish_date),
                    "created_by": current_username
                }
                announcements.insert(0, new_ann)
                if save_json("announcements", announcements):
                    log_activity(current_username, "Announcement Created", f"Created announcement: {title}")
                    st.toast("📢 Announcement published successfully!", icon="✅")
                    st.success("Announcement added!")
                    st.rerun()
                else:
                    st.error("Failed to save announcement.")

    st.markdown("<br>", unsafe_allow_html=True)

    # Search & Filter Bar
    c_s, c_p = st.columns([3, 1])
    with c_s:
        search_q = st.text_input("🔍 Search Announcements", placeholder="Search by title or content...").strip().lower()
    with c_p:
        p_filter = st.selectbox("Filter Priority", ["All Priorities", "High", "Medium", "Low"])

    filtered_anns = announcements
    if p_filter != "All Priorities":
        filtered_anns = [a for a in filtered_anns if a.get("priority") == p_filter]

    if search_q:
        filtered_anns = [
            a for a in filtered_anns 
            if search_q in a.get("title", "").lower() 
            or search_q in a.get("description", "").lower()
        ]

    # Display Announcements List
    st.markdown(f"### Active Announcements ({len(filtered_anns)})")

    if not filtered_anns:
        st.info("No announcements found.")
        return

    for ann in filtered_anns:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        
        p = ann.get("priority", "Low")
        badge_class = f"badge-{p.lower()}"
        
        col_t, col_b = st.columns([4, 1])
        with col_t:
            st.markdown(f"#### 📣 {ann.get('title')}")
            st.markdown(f"<span class='{badge_class}'>Priority: {p}</span> &nbsp;|&nbsp; 📅 <b>Published:</b> {ann.get('publish_date')} &nbsp;|&nbsp; 👤 <b>By:</b> {ann.get('created_by')}", unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            st.write(ann.get("description"))

        with col_b:
            with st.popover("⚙️ Options"):
                st.caption(f"ID: {ann.get('id')}")
                if st.button(f"🗑️ Delete", key=f"del_ann_{ann.get('id')}", use_container_width=True):
                    announcements = [a for a in announcements if a.get("id") != ann.get("id")]
                    save_json("announcements", announcements)
                    log_activity(current_username, "Delete Activity", f"Deleted announcement {ann.get('title')}")
                    st.toast("Deleted announcement.")
                    st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)
