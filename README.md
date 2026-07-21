# Live Demo : https://student-smart-campus-ai-1.onrender.com/

# 🎓 Student Smart Campus AI

An enterprise-grade, full-stack **Smart Campus Management System** built with **Python 3.12**, **Streamlit**, **Plotly**, custom **Glassmorphism CSS**, and an atomic, self-healing **JSON database**.

---

## 🌟 Key Features

- **🔐 Robust Hashed Authentication**: Secure login/registration system using SHA-256 with salt encoding, session management, and role-based access control (Admin / Staff).
- **📊 Dynamic Analytics Dashboard**:
  - Live metric cards (Total Students, Male/Female ratios, Announcements, Active Notices, Avg CGPA).
  - Interactive Plotly charts (Department distribution pie chart, Gender ratio bar chart, Academic performance spline chart, Attendance vs. CGPA correlation scatter plot).
- **➕ Student Record Enrollment**: Auto-generated Student IDs (`STU-YYYY-XXXX`), strict data validation (roll number uniqueness, email format, phone format), and activity logging.
- **✏️ Student Profile Management**: Fast search by ID or Roll Number, in-place edit functionality, and safe deletion with confirmation modals.
- **📜 Audit History & Log Export**: Full tracking of user actions (logins, logouts, additions, edits, deletions) with one-click CSV export and Admin log clearing capabilities.
- **📢 Campus Announcements & Notices**: Filterable notice cards with category badges (Academic, Exam, Holiday, Placement, General) and optional PDF download links.
- **🎨 Glassmorphism University UI**: Frosted glass container cards, smooth hover micro-animations, custom metric widgets, and responsive layout.

---

## 📁 Folder Architecture

```
Student_Smart_Campus_AI/
├── .streamlit/
│   └── config.toml           # Theme configuration and sidebar settings
├── app.py                     # Main application entry point & router
├── requirements.txt           # Required Python packages
├── runtime.txt                # Python runtime specification (python-3.12.0)
├── render.yaml                # Render cloud deployment settings
├── README.md                  # System documentation & setup guide
├── assets/
│   ├── logo.png               # University logo asset
│   └── background.jpg         # Modern campus background wallpaper
├── database/
│   ├── users.json             # Stored user accounts & hashed credentials
│   ├── students.json          # Student records database
│   ├── announcements.json     # Campus announcements
│   ├── notices.json           # Notice board circulars
│   └── history.json           # System audit log history
├── pages/
│   ├── login.py               # Login screen
│   ├── register.py            # User registration screen
│   ├── dashboard.py           # Dashboard analytics & charts
│   ├── add_student.py         # Add student record form
│   ├── update_student.py      # Edit/delete student records
│   ├── history.py             # System audit history & CSV export
│   ├── announcements.py     # Campus announcement manager
│   ├── notices.py             # Notice board circulars
│   └── logout.py              # Session termination screen
├── utils/
│   ├── auth.py                # Authentication, password hashing & session state
│   ├── database.py            # Exception-safe JSON database I/O handler
│   ├── helpers.py             # Activity logger, ID generator, CSV exporter
│   └── validation.py          # Data input validation functions
└── styles/
    └── style.css              # Custom Glassmorphism CSS design system
```

---

## 🔑 Default Credentials

Out-of-the-box demo accounts available for immediate login:

| Role | Username | Password |
|---|---|---|
| **Admin** | `admin` | `AdminPassword123!` |
| **Staff** | `staff` | `StaffPassword123!` |

---

## 🚀 How to Run Locally

1. **Clone or Open Project Directory**:
   ```bash
   cd Student_Smart_Campus_AI
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the Streamlit Application**:
   ```bash
   streamlit run app.py
   ```

4. Open `http://localhost:8501` in your browser.

---

## ☁️ Deployment (Render)

This repository includes pre-configured deployment files (`render.yaml`, `runtime.txt`, `requirements.txt`).

**Start Command for Render**:
```bash
streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```
