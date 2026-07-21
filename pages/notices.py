import datetime
import streamlit as st
from utils.database import load_json, save_json
from utils.helpers import log_activity

def render_notices_page():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <h2 style="color: #60a5fa;">📌 Campus Notice Board</h2>
            <p style="color: #94a3b8;">Official academic, placement, examination, and general circulars</p>
        </div>
    """, unsafe_allow_html=True)

    notices = load_json("notices")
    current_username = st.session_state.get("username", "Admin")

    # Form to create new notice
    with st.expander("📌 Post New Campus Notice", expanded=False):
        with st.form("add_notice_form", clear_on_submit=True):
            title = st.text_input("Notice Title", placeholder="e.g. Autumn Semester Registration Fee Schedule")
            description = st.text_area("Notice Description", placeholder="Enter notice content...")

            c1, c2 = st.columns(2)
            with c1:
                category = st.selectbox("📌 Category", ["Academic", "Exam", "Holiday", "Placement", "General"])
            with c2:
                expiry_date = st.date_input("⏳ Expiry Date", value=datetime.date.today() + datetime.timedelta(days=30))

            pdf_url = st.text_input("📄 PDF Attachment URL (Optional)", placeholder="https://example.com/notice.pdf")

            submit_notice = st.form_submit_button("📌 Post Notice", use_container_width=True)

        if submit_notice:
            if not title or not description:
                st.error("⚠️ Notice Title and Description are required.")
            else:
                new_notice = {
                    "id": f"NOT-{len(notices) + 101}",
                    "title": title.strip(),
                    "description": description.strip(),
                    "category": category,
                    "expiry_date": str(expiry_date),
                    "pdf_url": pdf_url.strip(),
                    "created_by": current_username
                }
                notices.insert(0, new_notice)
                if save_json("notices", notices):
                    log_activity(current_username, "Notice Created", f"Created notice: {title}")
                    st.toast("📌 Campus Notice posted!", icon="✅")
                    st.success("Notice created!")
                    st.rerun()
                else:
                    st.error("Failed to save notice.")

    st.markdown("<br>", unsafe_allow_html=True)

    # Category Filter Tabs
    categories = ["All Categories", "Academic", "Exam", "Holiday", "Placement", "General"]
    selected_cat = st.selectbox("📂 Filter by Notice Category", categories)

    filtered_notices = notices
    if selected_cat != "All Categories":
        filtered_notices = [n for n in notices if n.get("category") == selected_cat]

    st.markdown(f"### Published Circulars & Notices ({len(filtered_notices)})")

    if not filtered_notices:
        st.info("No notices available in this category.")
        return

    # Render Cards in 2-column grid
    cols = st.columns(2)
    for idx, notice in enumerate(filtered_notices):
        col_idx = idx % 2
        with cols[col_idx]:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            
            cat = notice.get("category", "General")
            st.markdown(f"#### 📌 {notice.get('title')}")
            st.markdown(f"<span class='badge-high'>Category: {cat}</span> &nbsp;|&nbsp; ⌛ <b>Expires:</b> {notice.get('expiry_date')}", unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            st.write(notice.get("description"))

            pdf_link = notice.get("pdf_url")
            if pdf_link:
                st.markdown(f"📄 [Download Official PDF Attachment]({pdf_link})")

            st.caption(f"Posted by: {notice.get('created_by', 'Admin')} | ID: {notice.get('id')}")

            if st.button("🗑️ Remove Notice", key=f"del_not_{notice.get('id')}", use_container_width=True):
                notices = [n for n in notices if n.get("id") != notice.get("id")]
                save_json("notices", notices)
                log_activity(current_username, "Delete Activity", f"Deleted notice {notice.get('title')}")
                st.toast("Notice removed.")
                st.rerun()

            st.markdown('</div>', unsafe_allow_html=True)
